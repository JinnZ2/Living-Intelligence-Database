# Exact evidence commands (2026-12-02)

GitHub state was read through authenticated, preconfigured `gh`, without browser or login:

```sh
gh repo view JinnZ2/Living-Intelligence-Database --json nameWithOwner,url,defaultBranchRef
gh pr view 25 --repo JinnZ2/Living-Intelligence-Database --json number,title,url,state,isDraft,headRefName,headRefOid,baseRefName,baseRefOid,mergeable,mergeStateStatus,body,commits,files,statusCheckRollup
gh api repos/JinnZ2/Living-Intelligence-Database/commits/main
git fetch origin '+refs/heads/*:refs/remotes/origin/*' 'refs/pull/25/head:refs/remotes/origin/pr-25-head'
git merge-base 04e0a7d05cfc1cbd65a079017b182c4e34dc1fcb 72e6831fcc5699e2e29e6659cdcf7d61c44e1863
git diff --binary ad2ae9b6c8e7bb685c07c989f11c9e528c9f323d 04e0a7d05cfc1cbd65a079017b182c4e34dc1fcb
git diff --binary ad2ae9b6c8e7bb685c07c989f11c9e528c9f323d 72e6831fcc5699e2e29e6659cdcf7d61c44e1863
git merge-tree --write-tree 04e0a7d05cfc1cbd65a079017b182c4e34dc1fcb 72e6831fcc5699e2e29e6659cdcf7d61c44e1863
```

The last command returned exit 1 and only `registry/DECLARED.json` as a conflict. No merge was performed in a branch/worktree. Exact versions were extracted with `git show <frozen-sha>:<path>`, hashed with SHA-256 and checked against `git hash-object`; blob IDs and source URLs are in MANIFEST.json. Base/main absence of added files is represented as ABSENT/VOID.

All target commands and their real exits are in ../checks/*.log. The fallback preflight used `python3 /home/ubuntu/wo_2026_12_02/register_repo/tools/agent_preflight.py <assigned-clone> --base main --no-fetch` after an explicit full-ref fetch. It was not copied, edited or globally configured. Its exact local-file hash is recorded here. No repository preflight or pull-request-triggered CI workflow existed.

The first working-directory command failed before cloning because the requested cwd did not yet exist. A later combined two-tree rule-inventory command returned no paths; it was corrected to separate `git ls-tree -r --name-only <ref>` commands for each frozen tree. Initial missing-jsonschema check failures and exploratory schema-harness invocation/projection errors are retained under ../checks/ with explicit names. Corrected checks establish one inherited full-envelope schema incompatibility and the canonical NO_CORRECTION failure; those are not dismissed as harness errors.
