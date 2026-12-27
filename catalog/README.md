# Catalog Metadata

The discovery pages in `discover/` contain 889 additional projects found through GitHub repository search. The initial search used 40 topics, public non-archived repositories, no forks, and at least 1,500 stars. Each entry links to the project and shows one matching topic with a short excerpt from its description. Topic matches are automatic and do not imply a tested setup or compatibility with other tools.

When promoting a project to a guide, remove its discovery row in the same change. Run the validator to check uniqueness across both collections. Use an unused episode number in the example below.

`repositories.json` assigns every episode in the master index to exactly one broad topic. The topic navigation in the root README is generated from this file; do not edit the content between `MEOWREPOLAB_CATEGORIES` markers by hand.

Allowed category ids:

- `ai-models-agents`
- `developer-workflow-performance`
- `automation-apps-workflows`
- `data-search-knowledge`
- `platform-infrastructure-security`

After adding a repository to the master episode table, assign it a category and a concise 7–15 word index summary, then regenerate the README:

```bash
python tools/update_catalog.py --add 113 --category developer-workflow-performance --summary "Fast command-line tool for repeatable development environments" --write
python tools/update_catalog.py
```

The second command must pass before opening a pull request. It catches a missing or duplicate classification, an unknown category, a table/catalog mismatch, missing episode guides, overly long summaries, and links or Discord invites in index descriptions.

## Community Picks

Suggestions enter the [review queue](https://github.com/MeowRepoLab/awesome-repo/issues?q=is%3Aissue+is%3Aopen+%22Repository+suggestion%22+in%3Atitle). Maintainers may suggest their own projects. There is no minimum star count for this route.

1. Check for duplicates, disclose the submitter’s connection, and inspect the upstream license, dependencies, permissions and setup code before running anything.
2. Reproduce a small example with disposable data. Check the expected result and a failure case when possible. If blocked, record what remains unverified and keep the project out of Featured.
3. Write a numbered guide with sources, tested revision, platform, prerequisites, commands, observed results, limitations and cleanup. Add it to Featured and one topic. Remove any duplicate discovery row.
4. Set `community_issue` to the original issue number in the catalog entry and run `python tools/update_catalog.py --write`, then validate. This generates the Community Picks section from the same guide records. Video selection is a separate editorial decision.
