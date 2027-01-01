cd /home/claude/tr
mk(){ out="$1"; wav=$2; shift 2; : > c.txt; for q in "$@"; do set -- $q; ffmpeg -y -v error -i $1.mp4 -frames:v $2 -vf scale=720:1280:flags=area -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p s_$1.mp4; echo "file s_$1.mp4" >> c.txt; done; [ -n "$X" ] && echo "file $X" >> c.txt
ffmpeg -y -v error -f concat -i c.txt -c copy v_$wav.mp4; ffmpeg -y -v error -i v_$wav.mp4 -i $wav.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 224k -shortest -movflags +faststart "$out"; }
X= mk "/home/claude/The jet becomes the warrior.mp4" warrior "trA 69" "trB 54" "trC 78" "trD 39" "trE 66"
ffmpeg -y -v error -f lavfi -i color=white:s=720x1280:r=30 -frames:v 15 -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p white.mp4
X=white.mp4; mk "/home/claude/The warrior becomes the siege gun.mp4" siege "sgA 72" "sgB 45" "sgC 84" "sgD 57" "sgE 60"
