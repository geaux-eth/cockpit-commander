python3 mix.py; f="/home/claude/The Dark Mage arrives.mp4"; ls -la "$f" || exit 1; ffprobe -v error -show_entries format=duration "$f"
C=$(python3 -c "import json;print(json.load(open('tl.json'))['C0'])")
for a in 0:2.5 2.6:0.5 3.1:2 5.15:1 6:3.3 9.33:0.7 10.2:1.2 11.85:0.25 12.15:0.4 12.6:0.9 13.7:0.7 14.5:1 15.5:1.4; do echo $a $(ffmpeg -hide_banner -ss $(python3 -c "print($C+${a%:*})") -t ${a#*:} -i "$f" -vn -af volumedetect -f null - 2>&1 | grep -o "mean_volume.*\|max_volume.*"); done
