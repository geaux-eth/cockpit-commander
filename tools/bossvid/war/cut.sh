cd /home/claude/war; : > c.txt
for q in "A 96" "B 81" "C 114" "D 105" "E 24"; do set -- $q; ffmpeg -y -v error -i wp$1.mp4 -frames:v $2 -vf scale=720:1280:flags=area -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p s$1.mp4; echo "file s$1.mp4" >> c.txt; done; echo "file sF.mp4" >> c.txt
ffmpeg -y -v error -f concat -i c.txt -c copy v.mp4; ffmpeg -y -v error -i v.mp4 -i war.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 224k -shortest -movflags +faststart "/home/claude/WARPATH arrives.mp4"
