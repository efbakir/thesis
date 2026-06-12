#!/usr/bin/env bash
# Build the Refusenik animatic: 32 storyboard stills (slow push-in) + Fraunces
# title cards (cards/*.png), silent, hard cuts (slow-cinema), gentle global fades.
# If film/clips/NN.mp4 exists it is used in place of still NN.
set -e
cd "$(dirname "$0")"

SRC="../nil-storyboard-images"
SEG="segments"; rm -rf "$SEG"; mkdir -p "$SEG"
W=1920; H=1080; FPS=25
idx=0
list="$SEG/list.txt"; : > "$list"

shot () { # $1=frame number  $2=duration
  local n="$1" dur="$2"
  local out; out="$SEG/$(printf '%03d' "$idx").mp4"
  local frames; frames=$(python3 -c "print(int($dur*$FPS))")
  if [ -f "clips/$n.mp4" ]; then
    ffmpeg -y -i "clips/$n.mp4" -t "$dur" -vf "scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},fps=${FPS}" -an -c:v libx264 -pix_fmt yuv420p -r $FPS "$out" -loglevel error
  else
    ffmpeg -y -loop 1 -i "$SRC/$n.png" -t "$dur" \
      -vf "scale=2912:1632,zoompan=z='min(1.0+0.0009*on,1.10)':d=${frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=${W}x${H}:fps=${FPS},format=yuv420p" \
      -c:v libx264 -pix_fmt yuv420p -r $FPS -an "$out" -loglevel error
  fi
  echo "file '$(basename "$out")'" >> "$list"; idx=$((idx+1))
}

card () { # $1=cards/cardX.png  $2=duration
  local png="$1" dur="$2"
  local out; out="$SEG/$(printf '%03d' "$idx").mp4"
  local fo; fo=$(python3 -c "print(round($dur-0.6,2))")
  ffmpeg -y -loop 1 -i "$png" -t "$dur" \
    -vf "scale=${W}:${H},fade=t=in:st=0:d=0.5,fade=t=out:st=${fo}:d=0.6,format=yuv420p" \
    -c:v libx264 -pix_fmt yuv420p -r $FPS -an "$out" -loglevel error
  echo "file '$(basename "$out")'" >> "$list"; idx=$((idx+1))
}

# ---- sequence ----
shot 1 3.4
for n in 2 3 4; do shot $n 2.6; done
card cards/cardA.png 4.0
for n in 5 6 7 8 9 10 11 12; do shot $n 2.6; done
card cards/cardB.png 4.0
for n in 13 14 15 16 17 18 19 20; do shot $n 2.6; done
card cards/cardC.png 4.0
for n in 21 22 23 24 25 26 27 28; do shot $n 2.6; done
card cards/cardD.png 6.0
for n in 29 30 31 32; do shot $n 2.8; done
card cards/cardE.png 5.0

# ---- concat ----
ffmpeg -y -f concat -safe 0 -i "$list" -c:v libx264 -pix_fmt yuv420p -r $FPS "$SEG/joined.mp4" -loglevel error
TOTAL=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SEG/joined.mp4")
FOUT=$(python3 -c "print(round($TOTAL-1.6,2))")
ffmpeg -y -i "$SEG/joined.mp4" -vf "fade=t=in:st=0:d=1.0,fade=t=out:st=${FOUT}:d=1.6,format=yuv420p" \
  -c:v libx264 -pix_fmt yuv420p -r $FPS -movflags +faststart "refusenik-animatic.mp4" -loglevel error

dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 refusenik-animatic.mp4)
size=$(du -h refusenik-animatic.mp4 | cut -f1)
echo "OK · refusenik-animatic.mp4 · ${dur}s · ${size} · segments=${idx}"
