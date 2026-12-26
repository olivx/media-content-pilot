# Publication checks

1. Stage only intended paths. Inspect the staged diff and all outgoing commits, including author and committer emails. Prefer the owner's verified GitHub noreply identity for public commits. Keep real environment files, signed URLs, private media and backups out of history. If a secret or unintended personal address is found, stop publication and address it with the owner. Never rewrite published history or force-push as routine cleanup.
2. Run the checks available for the slice. Record skipped checks and dependencies. Include an existing MP ID in related commit subjects. For maintenance use a descriptive subject and link the issue when available. Push only the intended refs, using an atomic push for interdependent updates when supported.
3. Look for an existing PR by head repository, branch, base and state. Do not duplicate or silently retarget one. Describe the actual diff, tests, exclusions and merge order. Verify the remote head SHA, file list, base, state and URL after creation. Keep merge and acceptance with the owner.

Use verified values and a sanitized body file. The example title assumes a planned ticket. Check all relevant matches before creation.

```sh
gh pr list --repo "$repo" --state all --limit 100 --head "$head" --json number,state,baseRefName,headRefName,headRepositoryOwner,url
gh pr create --repo "$repo" --base "$base" --head "$head" --title "[$ticket] $title" --body-file "$pr_body"
gh pr view "$pr" --repo "$repo" --json url,state,baseRefName,headRefOid,files
```
