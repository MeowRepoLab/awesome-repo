# Catalog Metadata

`repositories.json` assigns every episode in the master index to exactly one broad topic. The topic navigation in the root README is generated from this file; do not edit the content between `MEOWREPOLAB_CATEGORIES` markers by hand.

Allowed category ids:

- `ai-models-agents`
- `developer-workflow-performance`
- `automation-apps-workflows`
- `data-search-knowledge`
- `platform-infrastructure-security`

After adding a repository to the master episode table, assign it a category and a concise 7–15 word index summary, then regenerate the README:

```bash
python tools/update_catalog.py --add 101 --category developer-workflow-performance --summary "Fast command-line tool for repeatable development environments" --write
python tools/update_catalog.py
```

The second command must pass before opening a pull request. It catches a missing or duplicate classification, an unknown category, a table/catalog mismatch, missing episode guides, overly long summaries, and links or Discord invites in index descriptions.
