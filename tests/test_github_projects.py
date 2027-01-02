import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

script = Path(__file__).resolve().parents[1] / "skills/github-projects/scripts/audit.py"
spec = importlib.util.spec_from_file_location("board_audit", script)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
repo = "example-org/sample"


class BoardAuditTests(unittest.TestCase):
    def test_public_draft_and_private_issue(self):
        item = {"status": {"name": "Done"}, "content": {"__typename": "DraftIssue"}}
        result = audit.report(repo, True, "PRIVATE", [item])
        self.assertEqual(result["findings"], {"restricted_issue_details": 1, "draft_done": 1})
        self.assertNotIn("CLOSED", result["counts"])

    def test_issue_status_and_priority(self):
        issue = dict(__typename="Issue", state="OPEN", stateReason=None,
                     repository=dict(nameWithOwner=repo), milestone=None,
                     labels=dict(totalCount=1, nodes=[dict(name="P2")]))
        item = dict(content=issue, status=dict(name="Done"), priority=dict(name="P1"))
        result = audit.report(repo, False, "PRIVATE", [item])
        self.assertEqual(set(result["findings"]), {"priority_mismatch", "check_completion", "missing_milestone"})
        issue.update(state="CLOSED", stateReason="COMPLETED", milestone=dict(number=1))
        item["priority"]["name"] = "P2"
        self.assertFalse(audit.report(repo, False, "PRIVATE", [item])["findings"])
        issue["repository"]["nameWithOwner"] = "example-org/other"
        self.assertEqual(audit.report(repo, False, "PRIVATE", [item])["findings"], {"outside_repository": 1})

    def test_unavailable_item(self):
        with self.assertRaises(ValueError):
            audit.report(repo, False, "PRIVATE", [{"content": None}])

    def test_pagination_and_scope(self):
        args = SimpleNamespace(owner="example-org", number=4, user=False, repo=repo)
        def page(key, more):
            items = dict(nodes=[dict(id=key, isArchived=False)], pageInfo=dict(hasNextPage=more, endCursor=key))
            repos = dict(totalCount=1, nodes=[dict(nameWithOwner=repo, visibility="PRIVATE")])
            project = dict(id="sample", public=False, repositories=repos, items=items)
            return json.dumps(dict(data=dict(organization=dict(projectV2=project)))).encode()
        with patch.object(audit.subprocess, "check_output", side_effect=[page("a", True), page("b", False)]) as gh:
            self.assertEqual(len(audit.inventory(args)[2]), 2)
            query = json.loads(gh.call_args.kwargs["input"])
            self.assertEqual(query["variables"]["cursor"], "a")
            self.assertNotIn("mutation", query["query"])
        args.repo = "example-org/other"
        with patch.object(audit.subprocess, "check_output", return_value=page("x", False)):
            with self.assertRaises(ValueError):
                audit.inventory(args)
