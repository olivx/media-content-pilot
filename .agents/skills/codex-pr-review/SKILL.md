---
name: codex-pr-review
description: Check Codex review status, request a GitHub Codex review or triage its findings on specified pull requests. Use for review requests and status checks, not for publishing a PR or performing a local code review.
---

## Inspect before requesting

Confirm the repository and intended PR numbers. For “how do I test?”, explain the trigger. For status, inspect only. A branch update or opening a PR may already have started an automatic review. Use the owner's authorization for the requested PRs only.

Use the connected GitHub tools or, for github.com, run the read-only helper with the GitHub CLI authenticated. From the repository root, substitute the verified repository and PR numbers.

```sh
python3 -B .agents/skills/codex-pr-review/scripts/review_status.py "$repo" "$pr"
```

Compare the current head with the commit reviewed. Check the applicable `AGENTS.md` rules on the head and base, especially for stacked PRs. If the expected rules are missing, explain the mismatch before testing them. Synchronization is a separate [delivery operation](../github-delivery/SKILL.md).

Read the bot's comments as well as submitted reviews. It can finish without submitting a formal review. The helper reports evidence from the last 50 comments and 30 reviews, including observed bot metadata when available. Treat unknown formats, truncated history and requests without a verified commit as uncertain. Inspect the timeline before acting. A receipt with a short SHA is a hint. Use the full commit from the summary or a submitted review to confirm coverage. Never treat a user's text as bot output.

## Request and verify

- For an authorized request on an open, ready PR, recheck the head and timeline immediately before posting. Skip a queued, running or completed review of that head. An explicit rerun may supersede a completed result. Resolve ambiguous or failed requests first. A result on an older commit does not cover the current head.
- Post one general review request per eligible PR. A separate security review or a settings change needs its own instruction.

```sh
gh pr comment "$pr" --repo "$repo" --body '@codex review'
```

- Verify the comment URL and look for acknowledgment once. A posted command, the bot's eyes reaction, a running review and a completed result are distinct. If the write times out, inspect the comments before any retry. Do not repost an unacknowledged command. If there is no reaction, check the repository connection and review settings. Wait for completion only when requested.
- Report the PR, head, status, evidence link and unresolved findings. Verify each finding against the diff and a reproducible case before proposing changes. Do not quote secrets, apply fixes, resolve threads, approve or merge on the strength of a bot response. “No major issues” is limited to the reviewed commit.

[Official Codex review guide](https://developers.openai.com/codex/integrations/github/)
