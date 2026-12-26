# Publication checks

1. Stage only intended paths. Inspect the staged diff and all outgoing commits, including author and committer emails. Prefer the owner's verified GitHub noreply identity for public commits. Keep real environment files, signed URLs, private media and backups out of history. If a secret or unintended personal address is found, stop publication and address it with the owner. Never rewrite published history or force-push as routine cleanup.
2. Run the checks available for the slice. Record skipped checks and dependencies. Include an existing MP ID in related commit subjects. For maintenance use a descriptive subject. Put `Refs #N` in commit bodies. Avoid closing keywords in commits because they may reach the default branch independently. Push only the intended refs, using an atomic push for interdependent updates when supported.
3. Look for an existing PR by head repository, branch, base and state. Do not duplicate or silently retarget one. Describe the actual diff, tests, exclusions and merge order. Verify the remote head SHA, file list, base, state and URL after creation. Keep merge and acceptance with the owner.

## Link by outcome

Before opening or updating a PR, [confirm the issue](issues.md) and the repository's actual default branch. Put the appropriate line in the **PR description** for each issue, replacing N with its GitHub number.

| Contribution | Line |
|---|---|
| Partial delivery, related work or a non-default base | `Refs #N` |
| Completes a feature, improvement or maintenance ticket on the default branch | `Closes #N` |
| Completes a bug fix on the default branch | `Fixes #N` |

Keep partial bug fixes on `Refs`. Preserve unrelated description text. For a stack, re-evaluate the links when a base changes. If a child merges into a parent, carry each completed ticket's closing line to the PR that will actually deliver it to the default branch. Check that the final diff satisfies those tickets before adding the lines.

Use verified values and a sanitized body file. The example title assumes a planned ticket. Check all relevant matches before creation.

```sh
gh pr list --repo "$repo" --state all --limit 100 --head "$head" --json number,state,baseRefName,headRefName,headRepositoryOwner,url
gh pr create --repo "$repo" --base "$base" --head "$head" --title "[$ticket] $title" --body-file "$pr_body"
gh pr view "$pr" --repo "$repo" --json url,state,isDraft,baseRefName,headRefOid,files,closingIssuesReferences
```

Compare the returned closing issue numbers with the intended set after creation, edits and base changes. A manual Development link can also close a ticket. Investigate any missing or unexpected link before merge. Check each [issue status](issues.md) separately. If linking left a ready delivery in Backlog, update the open ticket to In review and verify it. Never close an issue just because a PR was opened or reviewed.

After the owner merges, confirm each closing issue is completed and any partial ticket remains open. Investigate exceptions before changing state. See [GitHub linking rules](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue).
