# GitHub Issues board

## Find or create one ticket

Check [planning conventions](../../../../docs/planning/README.md) and the relevant phase records. Search open and closed issues before creating anything. Match the exact bracketed MP ID in the title, checking further pages if needed. A GitHub number and an MP ID are independent. For maintenance outside the roadmap search by title and scope, without inventing an MP ID. Resolve ambiguous or closed matches before creating or reopening anything.

For authorized ticket intake or PR delivery, reuse the matching issue or create one if missing. Follow the [ticket template](../../../../.github/ISSUE_TEMPLATE/ticket.md). Include the operator outcome, acceptance checks, exclusions and links to relevant decisions and the phase plan. Write in English and omit private data, credentials and raw logs. Verify the URL and body. Link planned tickets in the phase records.

For planned work, set `ticket` to the bare MP ID. Run the creation command only after confirming there is no match.

```sh
gh issue list --repo "$repo" --state all --limit 100 --search "\"$ticket\" in:title" --json number,title,state,url
gh issue create --repo "$repo" --title "[$ticket] $title" --body-file "$issue_body"
```

## Move the ticket

Read the native issue status at each actual transition. Keep the current status if it already matches. Use the repository's issue number for `number`.

| Observed work | Native status |
|---|---|
| Captured for later | Backlog |
| Selected and ready to start | Todo |
| Implementation underway, draft PR or changes requested | In progress |
| Deliverable ready for owner review | In review |
| Completing PR merged into the default branch | Verify Done and closed as completed |

For a blocker, record the cause and recovery condition on the ticket, retaining its current open status. A partial PR alone does not put an entire ticket in review. Check the timeline before regressing an existing status. Preserve deliberate owner changes.

If the connector lacks native status fields, use the [issue REST endpoint](https://docs.github.com/en/rest/issues/issues#update-an-issue). Read before writing and re-read afterward. Only set an open status on an open issue. A status write can reopen a closed issue. Use the following example only when starting implementation.

```sh
gh api "repos/$repo/issues/$number" --jq '[.number,.state,.status.name,.state_reason]'
gh api --method PATCH "repos/$repo/issues/$number" -f status='In progress'
gh api "repos/$repo/issues/$number" --jq '[.number,.state,.status.name,.state_reason]'
```

If the status field is unavailable, rejected or unchanged, report the discrepancy. Never substitute a close, label, Project or workflow. After a merge, verify the closing reason and record evidence before updating the local phase snapshot. Preserve the history and regenerate the snapshot as described in the planning guide.
