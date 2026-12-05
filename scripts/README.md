# Regenerating the list

```sh
mkdir -p /tmp/orca-cat
for f in orca-catalog.json:community.json directory.json:directory.json status.json:status.json; do
  gh api repos/stablyai/orca-community-plugins/contents/${f%%:*} -H "Accept: application/vnd.github.raw" > /tmp/orca-cat/${f##*:}
done
gh api repos/stablyai/orca-plugins/contents/orca-catalog.json -H "Accept: application/vnd.github.raw" > /tmp/orca-cat/official.json
python3 scripts/generate.py /tmp/orca-cat .   # writes README.md and README.zh-CN.md
```

Sections are assigned by keyword rules in `generate.py`; fix misplaced entries by adjusting the rules.

Chinese descriptions live in `i18n/zh-CN.json` (plugin id -> text). The script prints the ids still missing a translation; add them there and rerun.

## Weekly update

`.github/workflows/update.yml` runs every Monday 01:00 UTC (and on demand from the Actions tab). It downloads both catalogs, reruns the script and commits only if something other than the date changed. New and removed plugins are recorded in `CHANGELOG.md`; `data/plugins.json` is the snapshot it compares against.

New plugins have no Chinese description until someone adds it to `i18n/zh-CN.json`; until then the Chinese pages show the English text.

## Curation

The curated `README.md` shows the top 8 plugins by stars per category. Edit `curation.json` to change that: `pin` puts plugin ids first in their category, `exclude` hides them from the curated page (they stay in `ALL.md`).

## Weekly update

`.github/workflows/update.yml` runs every Monday 01:00 UTC (and on demand from the Actions tab). It downloads both catalogs, reruns the script and commits only if something other than the date changed. New and removed plugins are recorded in `CHANGELOG.md`; `data/plugins.json` is the snapshot it compares against.

New plugins have no Chinese description until someone adds it to `i18n/zh-CN.json`; until then the Chinese pages show the English text.

## Curation

The curated `README.md` shows the top 8 plugins by stars per category. Edit `curation.json` to change that: `pin` puts plugin ids first in their category, `exclude` hides them from the curated page (they stay in `ALL.md`).
