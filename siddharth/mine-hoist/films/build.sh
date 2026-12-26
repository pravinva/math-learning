#!/bin/bash
# Usage: bash build.sh [Film1 Film2 ...]   Output: ../video/*.mp4, *.vtt, *.jpg and ../frames/*.jpg
cd "$(dirname "$0")" || exit 1
MANIM=../../dpen100/manim-decision-loops/.venv/bin/manim
# Homebrew dvisvgm does not find the TeX configuration by itself.
export TEXMFCNF="$(dirname "$(kpsewhich texmf.cnf)")" TEXMFROOT="$(kpsewhich -var-value TEXMFROOT)" TEXMFDIST="$(kpsewhich -var-value TEXMFDIST)"
mkdir -p media ../video ../frames
films=("$@"); [ ${#films[@]} -eq 0 ] && films=(Film1 Film2 Film3 Film4 Film5)
for f in "${films[@]}"; do
  ( "$MANIM" -qm --disable_caching --media_dir "media/$f" hoist_films.py "$f" > "media-$f.log" 2>&1 \
    && ffmpeg -y -loglevel error -i "media/$f/videos/hoist_films/720p30/$f.mp4" -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p \
       -c:a aac -b:a 96k -ac 1 -movflags +faststart "../video/$f.mp4" \
    && python3 finish.py "$f" && echo "$f ok" || { echo "$f FAILED"; rg -v '^\s*$' "media-$f.log" | tail -14; } ) &
done
wait
