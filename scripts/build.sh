#!/usr/bin/env bash
# Build both language editions. Chinese comes from book.toml; English is the same
# source tree with five overrides, because mdBook has no --config flag and two
# book.toml files would drift. This script is the one place those overrides live.
set -euo pipefail
cd "$(dirname "$0")/.."

MD=scripts/md.sh
STAGE=book.staging

# GitHub Pages serves a project site under /<repo>/, so both editions need to know
# their base path. Empty locally: relative links keep working from any directory.
BASE="${SITE_BASE:-}"

# Build into a staging directory and swap at the end, so a build that dies halfway
# leaves the previous book/ intact instead of a half-written site.
rm -rf "$STAGE"

python3 scripts/sync-assets.py

MDBOOK_OUTPUT__HTML__SITE_URL="$BASE/" "$MD" build --dest-dir "$STAGE/zh"

MDBOOK_BOOK__TITLE="Annotation as Measurement" \
MDBOOK_BOOK__DESCRIPTION="Measuring and Accepting AI Training Data" \
MDBOOK_BOOK__LANGUAGE="en" \
MDBOOK_BOOK__SRC="src/en" \
MDBOOK_OUTPUT__HTML__SITE_URL="$BASE/en/" \
  "$MD" build --dest-dir "$STAGE/en"

mkdir -p book
rm -rf book/zh book/en
mv "$STAGE/zh" book/zh
mv "$STAGE/en" book/en

cat > book/index.html <<'HTML'
<!DOCTYPE html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>标注即测量 · Annotation as Measurement</title>
<style>
  body { font-family: system-ui, -apple-system, "Segoe UI", "Noto Sans CJK SC", sans-serif;
         max-width: 46rem; margin: 0 auto; padding: 3rem 1.25rem 4rem; line-height: 1.75; }
  h1 { font-size: 1.9rem; margin: 0 0 .25rem; }
  .sub { color: #666; margin: 0 0 2rem; }
  ul.editions { list-style: none; padding: 0; font-size: 1.15rem; }
  ul.editions li { margin: .4rem 0; }
  footer { margin-top: 3rem; padding-top: 1.25rem; border-top: 1px solid #ddd;
           font-size: .875rem; color: #555; }
  code { background: #f4f4f4; padding: .1rem .3rem; border-radius: 3px; }
</style>
<body>
<h1>标注即测量</h1>
<p class="sub">AI 数据标注的测量与验收<br>
<em>Annotation as Measurement: Measuring and Accepting AI Training Data</em></p>

<p>标签是构念的指标，不是构念。所以标注能被做对，也能被证伪；这本书只认三种证据：外部锚、盲标信度、独立保留集上的增益。</p>

<ul class="editions">
  <li><a href="zh/">中文版</a></li>
  <li><a href="en/">English edition</a></li>
</ul>

<footer>
<p>书中每个数字都能用仓库里的命令复算；正文贴出的代码由门禁对着模块逐字节校验。<br>
Every number is recomputable from the repository, and every pasted code block is checked against the module it came from.</p>
<p>正文 <a href="https://github.com/yusiwen/annotation-as-measurement">CC BY-NC-SA 4.0</a>；
配套代码 <a href="https://github.com/yusiwen/annotation-as-measurement/blob/main/LICENSE">Apache-2.0</a>；
贯穿案例是合成夹具，见附录 D。<br>
Prose CC BY-NC-SA 4.0 · code Apache-2.0 · the running case is a synthetic fixture (Appendix D).</p>
<p><a href="https://github.com/yusiwen/annotation-as-measurement">源码与问题追踪 / source and issues</a></p>
</footer>
</body>
HTML

rm -rf "$STAGE"
echo "built: book/zh (中文) and book/en (English)"
