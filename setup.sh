#!/bin/bash
# One-time setup per session (~5 min). Idempotent.
set -e
D="$(cd "$(dirname "$0")" && pwd)"
pip install --break-system-packages -q playwright sherpa-onnx soundfile numpy scipy pillow
which google-chrome >/dev/null || which chromium >/dev/null || python3 -m playwright install chromium
[ -d ~/fonts/node_modules/@fontsource/caveat ] || { mkdir -p ~/fonts && npm i --silent --prefix ~/fonts @fontsource/caveat @fontsource/caveat-brush @fontsource/patrick-hand-sc; }
M=~/models/kokoro-int8-multi-lang-v1_0
if [ ! -d $M ]; then mkdir -p ~/models && cd ~/models && curl -sSL -O https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-int8-multi-lang-v1_0.tar.bz2 && tar xjf kokoro-int8-multi-lang-v1_0.tar.bz2 && rm kokoro-int8-multi-lang-v1_0.tar.bz2; fi
# lexicon = stock US lexicon + the channel's names (timeline.py reads lexicon-xus-en.txt)
[ -f $M/lexicon-xus-en.txt ] || cp $M/lexicon-us-en.txt $M/lexicon-xus-en.txt
grep -q "^stambovsky " $M/lexicon-xus-en.txt || cat "$D/lexicon_extra.txt" >> $M/lexicon-xus-en.txt
echo "setup ok"
