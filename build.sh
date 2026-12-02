#!/bin/sh
# Build "Mining Helium-3 on the Moon" to PDF.
#
# Usage: ./build.sh
set +e
cd "$(dirname "$0")"
SRC=source
OUT=output
mkdir -p "$OUT"

# 0. make the book fonts available to fontconfig (Outfit)
mkdir -p "$HOME/.fonts"
cp fonts/Outfit-*.ttf "$HOME/.fonts/" 2>/dev/null || true
fc-cache -f >/dev/null 2>&1 || true

# 1. figures, all computed from code/model.py
# The figure generator refuses to save a figure it cannot lay out
# cleanly, so a failure here must stop the build rather than leave the
# book with stale figures.
python3 build/make_figures.py >/dev/null || {
  echo "FAILED: make_figures.py could not lay out every figure cleanly"
  exit 1
}

# 2. covers: the front plate is page 1 and the back plate is the last page.
./build/make_covers.sh >/dev/null || {
  echo "FAILED: make_covers.sh"
  exit 1
}

# 3. word count from the book's own source text
python3 - <<'PY'
import re, pathlib
src = pathlib.Path("source")
files = sorted(src.glob("chapters/*.tex")) + [src/"frontmatter.tex", src/"backmatter.tex"]
words = 0
for f in files:
    if not f.exists():
        continue
    t = f.read_text(encoding="utf-8")
    t = re.sub(r"\\(begin|end)\{[^}]*\}(\[[^\]]*\])?", " ", t)
    t = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", " ", t)
    t = re.sub(r"[{}$^_&~\\]", " ", t)
    t = re.sub(r"\s+", " ", t)
    words += len([w for w in t.split() if re.search(r"[A-Za-z0-9]", w)])
pathlib.Path("source/generated.tex").write_text(
    chr(92)+"newcommand{"+chr(92)+"bookPages}{PLACEHOLDER_PAGES}" + chr(10) +
    chr(92)+"newcommand{"+chr(92)+"bookWords}{PLACEHOLDER_WORDS}" + chr(10),
    encoding="utf-8")
pathlib.Path("source/.wordcount").write_text(str(words), encoding="utf-8")
print("body word count:", words)
PY

# 4. typeset
cd "$SRC"
xelatex -interaction=nonstopmode -halt-on-error main.tex >/dev/null || true
xelatex -interaction=nonstopmode main.tex >/dev/null
if [ -f main.aux ]; then makeindex -q main.idx 2>/dev/null || true; fi
xelatex -interaction=nonstopmode main.tex >/dev/null
xelatex -interaction=nonstopmode main.tex >/dev/null

# 5. page count, then refresh the colophon
TOTAL=$(pdfinfo main.pdf | awk '/^Pages:/{print $2}')
PAGES=$((TOTAL - 2))
WORDS=$(cat .wordcount 2>/dev/null || echo 0)
python3 - "$PAGES" "$WORDS" <<'PY'
import sys, pathlib
pages, words = sys.argv[1], int(sys.argv[2])
B = chr(92)
pathlib.Path("generated.tex").write_text(
    B + "newcommand{" + B + "bookPages}{" + pages + "}" + chr(10) +
    B + "newcommand{" + B + "bookWords}{" + format(words, ",") + "}" + chr(10),
    encoding="utf-8")
PY
xelatex -interaction=nonstopmode main.tex >/dev/null
xelatex -interaction=nonstopmode main.tex >/dev/null
cd ..
cp "$SRC/main.pdf" "$OUT/Helium-3-from-the-Moon.pdf"
echo "PAGES=$PAGES (of $TOTAL including covers)  WORDS=$WORDS"
pdfinfo "$OUT/Helium-3-from-the-Moon.pdf" | head -8

# 6. verification gates
python3 build/verify.py
