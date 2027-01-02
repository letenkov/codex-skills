"""Read-only inventory of active items on a single-repository GitHub project."""
import argparse
from collections import Counter
import json
import re
import subprocess
import sys

QUERY = """
query($owner:String!, $number:Int!, $cursor:String) {
  OWNER_KIND(login:$owner) {
    projectV2(number:$number) {
      id public
      repositories(first:100) { totalCount nodes { nameWithOwner visibility } }
      items(first:50, after:$cursor) {
        pageInfo { endCursor hasNextPage }
        nodes {
          id isArchived
          status:fieldValueByName(name:"Status") {
            ...on ProjectV2ItemFieldSingleSelectValue { name }
          }
          priority:fieldValueByName(name:"Priority") {
            ...on ProjectV2ItemFieldSingleSelectValue { name }
          }
          content {
            __typename
            ...on Issue {
              number state stateReason ISSUE_TYPE_FIELD repository { nameWithOwner }
              milestone { number }
              labels(first:100) { totalCount nodes { name } }
            }
            ...on PullRequest { repository { nameWithOwner } }
          }
        }
      }
    }
  }
}
"""


def inventory(args):
    kind = "user" if args.user else "organization"
    fields = "issueType { name }" if getattr(args, "require_issue_types", False) else ""
    query = QUERY.replace("OWNER_KIND", kind).replace("ISSUE_TYPE_FIELD", fields)
    cursor = None
    seen = set()
    project_id = None
    while True:
        request = dict(query=query,
                       variables=dict(owner=args.owner, number=args.number, cursor=cursor))
        raw = subprocess.check_output(["gh", "api", "graphql", "--input", "-"],
                                      input=json.dumps(request).encode(), stderr=subprocess.PIPE)
        response = json.loads(raw)
        if response.get("errors"):
            raise ValueError("Incomplete GraphQL response")
        project = response["data"][kind]["projectV2"]
        repos = project["repositories"]
        if (repos["totalCount"] != 1 or len(repos["nodes"]) != 1 or
                repos["nodes"][0]["nameWithOwner"].lower() != args.repo.lower()):
            raise ValueError("Check linked repositories and access")
        identity = (project["id"], project["public"], repos["nodes"][0]["visibility"])
        if project_id is None:
            project_id = identity
            items = []
        if project_id != identity:
            raise ValueError("Project changed during audit")
        page = project["items"]
        for item in page["nodes"]:
            if item["id"] in seen:
                raise ValueError("Duplicate item during pagination")
            seen.add(item["id"])
            if not item["isArchived"]:
                items.append(item)
        if not page["pageInfo"]["hasNextPage"]:
            return identity[1], identity[2], items
        after = page["pageInfo"]["endCursor"]
        if not after or cursor == after or not page["nodes"]:
            raise ValueError("Invalid cursor")
        cursor = after


def report(repo, public, visibility, items, *, require_issue_types=False):
    counts, flags = Counter(), Counter()
    if public and visibility != "PUBLIC":
        flags["restricted_issue_details"] += 1
    for item in items:
        content = item.get("content") or {}
        kind = content.get("__typename")
        if kind not in ("DraftIssue", "Issue", "PullRequest"):
            raise ValueError("Inaccessible project item")
        counts[kind] += 1
        status = (item.get("status") or {}).get("name")
        counts["status/" + (status or "unset")] += 1
        if not status:
            flags["missing_status"] += 1
        if kind == "DraftIssue":
            flags["draft_done" if status == "Done" else "draft"] += 1
            continue
        if content["repository"]["nameWithOwner"].lower() != repo.lower():
            flags["outside_repository"] += 1
            continue
        if kind != "Issue":
            continue
        if require_issue_types:
            issue_type = content["issueType"]
            if issue_type is None:
                flags["missing_issue_type"] += 1
            else:
                counts["issue_type/" + issue_type["name"]] += 1
        counts[content["state"]] += 1
        completed = content["state"] == "CLOSED" and content["stateReason"] == "COMPLETED"
        if (status == "Done") != completed:
            flags["check_completion"] += 1
        if not content["milestone"]:
            flags["missing_milestone"] += 1
        labels = content["labels"]
        if labels["totalCount"] != len(labels["nodes"]):
            raise ValueError("Incomplete label list")
        if not labels["nodes"]:
            flags["missing_labels"] += 1
        priority = (item.get("priority") or {}).get("name")
        levels = {x["name"] for x in labels["nodes"] if re.fullmatch(r"P[0-9]+", x["name"])}
        if levels and levels != {priority}:
            flags["priority_mismatch"] += 1
    return dict(public=public, repository_visibility=visibility, active=len(items),
                counts=dict(counts), findings=dict(flags))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("owner")
    parser.add_argument("number", type=int)
    parser.add_argument("repo", help="owner/repository")
    parser.add_argument("--user", action="store_true")
    parser.add_argument("--require-issue-types", action="store_true",
                        help="Count native issue types and flag untyped repository issues")
    args = parser.parse_args()
    if args.number < 1 or not re.fullmatch(r"[\w.-]+/[\w.-]+", args.repo):
        parser.error("Expected a positive project number and owner/repository")
    try:
        result = report(args.repo, *inventory(args), require_issue_types=args.require_issue_types)
    except (OSError, subprocess.SubprocessError, KeyError, TypeError, ValueError, AttributeError):
        print("Audit incomplete. Check gh access, owner, project and repository scope.", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return int(bool(result["findings"]))


if __name__ == "__main__":
    sys.exit(main())
