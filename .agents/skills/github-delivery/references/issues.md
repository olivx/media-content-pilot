# Ticket and issue

- Read the applicable phase spec, plan, status and history. Use the existing MP identifier for planned work. For repository maintenance outside the product roadmap, use a descriptive issue title and reference its GitHub number without inventing a phase or ticket ID. For new planned work follow [planning conventions](../../../../docs/planning/README.md) and check active branches for reserved IDs.
- For planned work search **open and closed** issues by exact bracketed ticket ID. For maintenance, search by scope and title. Match the actual title, including when search returns partial hits. Reuse the matching issue. Investigate a closed issue or ambiguous match before reopening or creating another. An MP identifier and GitHub number are different.
- If an issue is requested and missing, use the repository's ticket template when present. Write in English. Include the operator outcome, rationale, acceptance checks, exclusions and links to available evidence. Keep private channel details, local paths, credentials and raw logs out of public content.
- Verify the returned URL and body. When a phase owns this work, link the issue from its record and reference it in related commit bodies and PRs with `Refs #N`. Preserve prior decisions. For product progress, update the phase history and handoff, regenerate the board with `python -B docs/planning/board.py --write` and run it again without `--write`. Leave the board untouched for a review-only request.

For planned work use the bare ticket ID in the variable, for example `MP-053`. Check all relevant results before creating an issue.

```sh
gh issue list --repo "$repo" --state all --limit 100 --search "\"$ticket\" in:title" --json number,title,state,url
gh issue create --repo "$repo" --title "[$ticket] $title" --body-file "$issue_body"
```
