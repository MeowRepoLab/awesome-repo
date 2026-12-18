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
python tools/update_catalog.py --add 112 --category developer-workflow-performance --summary "Fast command-line tool for repeatable development environments" --write
python tools/update_catalog.py
```

The second command must pass before opening a pull request. It catches a missing or duplicate classification, an unknown category, a table/catalog mismatch, missing episode guides, overly long summaries, and links or Discord invites in index descriptions.
