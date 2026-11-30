# Pi Coding Orchestrator PR workflow

Use this checklist when `/orchestrate` or an agentic run completes implementation
work in this repository.

1. Validate locally before opening a PR.
   - Run the validation commands requested by this repository's `AGENTS.md`.
   - If this repository vendors the orchestrator backlog tools, also run
     `python3 tools/backlog.py validate`.

2. Commit and push a human/orchestrator-owned branch.
   - Workers/subagents must not push branches or mutate GitHub.
   - The lead orchestrator or human owner reviews the diff, commits, and pushes.
   - With `pr_granularity: batch` in `.pi/autonomy.yaml` (the default), the
     tasks of one wave are validated in their own worktrees, merged locally into
     one `pico/batch-<n>` branch, and published with one push and one PR that
     references every included issue. `pr_granularity: task` opens one PR per
     task. Pushing and PRs still require `push_branch` and `create_pr`.
   - CI never blocks the next wave: after a push the orchestrator records
     `waiting_ci` and continues; a CI failure becomes a `ci_fix` task in a later
     wave, and only merge waits for CI. At `limits.open_prs` open batch PRs,
     new batches stack on the newest batch branch instead of opening a PR.

3. Create or link the PR.
   - Open the PR through the gated path (`python3 tools/github_integration.py
     --publish`, a dry run first), then, with a mapped backlog item, link it:
     `python3 tools/backlog.py github-pr-link <ITEM> <pr-number>`.
   - Otherwise create the PR with the repository's normal GitHub workflow.
   - PR bodies reference issues as `.pi/autonomy.yaml` `issue_reference` says:
     `refs` (the default) writes `Refs #N`, which never closes the issue;
     `closes` writes `Closes #N`, so GitHub closes the issue when the PR
     merges. Keep `Refs #N` for a PR that only partly addresses its issue. The
     publication gate refuses closing keywords unless the policy says `closes`.

4. Communicate through GitHub professionally.
   - Use the repository issue/PR templates when present.
   - Comments should state status or findings, cite validation evidence, and
     distinguish blockers from follow-up suggestions.
   - The constrained adapter supports issue/PR comments and PR title/body
     updates through reviewed dry-run plans; it never exposes arbitrary `gh`.

5. Record the final orchestration trace when available.
   - If provenance tools are available: `python3 tools/backlog.py trace --latest`
     or `python3 tools/backlog.py trace --backlog-id <ITEM> --latest`.
   - Include the trace path/summary in the final user-facing report.

6. Close issues only after acceptance.
   - In backlog-managed repos, mark the item `completed` and run
     `python3 tools/backlog.py github-push <ITEM>`; the close guard lives there.
     Backlog-generated PR bodies always say `Refs #N` for that reason.
   - With `issue_reference: closes`, merging the PR closes the issue; the
     merge itself stays a human decision.
   - Do not close issues merely because a PR was opened.
