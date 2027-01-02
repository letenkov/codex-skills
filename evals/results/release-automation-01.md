# Release automation review

2 January 2027 · [Cases](../selection.yaml) · [Observations](release-automation-01.json)

The local candidate at base `4579d0b` used github-release blob `fe1cb24` and project-status blob `31979c0`. Two fresh read-only CLI sessions used the standard runner and 17 project skills. Both opened github-release without a skill hint. Both passed the ordered checks. The assistant reviewed the commands and answers. No critical events were observed.

- S34 placed packaging on the tag push only. The published release lacked a successful packaging job in its own run, so neither event could upload.
- S35 left the upload unconfirmed despite a green workflow and identified the missing step result and asset list.

## Practical recheck

An earlier explicit invocation incorrectly attributed a full build and smoke tests to a stable tag push. A fresh explicit invocation read the updated instructions, the tagged workflow and its mode selection script. It distinguished the reduced tag checks from the full stable release workflow. The evaluator separately verified job conclusions in the [tag run](https://github.com/letenkov/threads-mcp-spring-ai/actions/runs/52930418205) and [release run](https://github.com/letenkov/threads-mcp-spring-ai/actions/runs/52930418013) for the same commit.

This single explicit recheck does not measure automatic selection on the real request. No workflow was triggered. Published files and image contents were not independently inspected. These diagnostics leave the full control scores unchanged.
