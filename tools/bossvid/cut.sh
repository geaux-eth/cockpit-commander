for q in "A 3.4" "B 2.9" "C 4.6" "D 3.6" "E 0.8"; do set -- $q; n=$(python3 -c "print(round($2*30))"); ffmpeg -y -v error -i dk$1.mp4 -frames:v $n -vf scale=720:1280:flags=area -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p s$1.mp4; done
printf "file sA.mp4\nfile sB.mp4\nfile sC.mp4\nfile sD.mp4\nfile sE.mp4\nfile sF.mp4\n" > c.txt; ffmpeg -y -v error -f concat -i c.txt -c copy v.mp4
ffmpeg -y -v error -i v.mp4 -i drak.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 224k -shortest -movflags +faststart "/home/claude/DRAKKEN arrives.mp4"
