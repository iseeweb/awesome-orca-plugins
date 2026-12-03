# Regenerating the list

```sh
mkdir -p /tmp/orca-cat
for f in orca-catalog.json:community.json directory.json:directory.json status.json:status.json; do
  gh api repos/stablyai/orca-community-plugins/contents/${f%%:*} -H "Accept: application/vnd.github.raw" > /tmp/orca-cat/${f##*:}
done
gh api repos/stablyai/orca-plugins/contents/orca-catalog.json -H "Accept: application/vnd.github.raw" > /tmp/orca-cat/official.json
python3 scripts/generate.py /tmp/orca-cat README.md
```

Sections are assigned by keyword rules in `generate.py`; fix misplaced entries by adjusting the rules.
