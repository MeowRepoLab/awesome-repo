# 112 — Prism

[Project](https://github.com/ThamaraiselvanS2005/prism) · [MIT license](https://github.com/ThamaraiselvanS2005/prism/blob/99286dd76be03a414f11d51fc529bbbf7d6ff3e1/LICENSE) · [Community Pick suggested by the maintainer in #21](https://github.com/MeowRepoLab/awesome-repo/issues/21)

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Use Prism when a translated checkout button loses text. If the words are present but clipped, let the button wrap. If a variable changed in the translation file, fix the translation first.

## ⚙️ Requirements & Notes

- The layout demo needs a browser. The JSON checker needs Node.js 22 or newer and a copy of the repository. The commands below use Git and PowerShell. Neither example needs a login or an npm install.
- We tested the [pinned revision](https://github.com/ThamaraiselvanS2005/prism/tree/99286dd76be03a414f11d51fc529bbbf7d6ff3e1) on Windows with Edge 159 and Node.js 24.22.1. The hosted demo can change.
- Use small UTF-8 JSON objects up to 1 MiB each. The checker compares structure and placeholders. It cannot tell whether a translation sounds natural.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->

## Try the layout demo

Open the [Tamil checkout example](https://thamaraiselvans2005.github.io/prism/#lang=ta&scale=200&width=232). Set width to 232 px and compare **Single line** with **Wrapping**. Increase text size from 100% to 200%.

| Text size | Single-line overflow | Wrapping overflow |
| --- | ---: | ---: |
| 100% | 58 px | 0 px |
| 150% | 189 px | 0 px |
| 200% | 319 px | 0 px |

These are our measurements using the pinned demo in Edge. Different fonts can change the numbers. The wrapping button grows taller. Check that adjacent lines remain legible even when horizontal overflow reaches zero.

## ⚡ Quick Install Commands

Start in a fresh directory. Check the Node version before continuing. The checkout pins the same source we reviewed.

```powershell
node --version
git clone https://github.com/ThamaraiselvanS2005/prism.git prism-112
Set-Location prism-112
git checkout --detach 99286dd76be03a414f11d51fc529bbbf7d6ff3e1
node scripts/check-translations.mjs examples/en.json examples/de.json --keys
$LASTEXITCODE
```

**What to check** — Exit code **1** is intentional. Of six source strings, one empty checkout label blocks the check. Two more need review. The guest message uses `{{user}}` where the source expects `{{name}}`, and the save label is still in English. The JSON example uses German, independently of the Tamil layout demo.

## Fix a copy and check again

This command writes a new file and refuses to overwrite an existing one. It leaves the original examples intact.

```powershell
node -e "const f=require('node:fs'), d=JSON.parse(f.readFileSync('examples/de.json','utf8')); Object.assign(d.cart,{checkout:'Weiter zur Kasse',guest:'Hallo {{name}}',save:'Änderungen speichern'}); f.writeFileSync('de.fixed.json',JSON.stringify(d),{flag:'wx'})"
node scripts/check-translations.mjs examples/en.json de.fixed.json
$LASTEXITCODE
```

Expect **0 findings** and exit code **0**. To make mismatched placeholders block a build, run the original check with `--fail-placeholders`. The sample then has two blocking findings. Exit code **2** means the comparison could not finish. Check the current directory, file paths, encoding and JSON syntax.

For cleanup, discard only your generated `de.fixed.json` when finished. No service was started. See the [upstream checker documentation](https://github.com/ThamaraiselvanS2005/prism/blob/99286dd76be03a414f11d51fc529bbbf7d6ff3e1/docs/TRANSLATION-CI.md) for strict mode and baseline comparisons.

[Back to Community Picks](../README.md#community-picks)
