cd /home/claude/war; P="-c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p"; N=../worlds/np
t(){ ffmpeg -y -v error -i $1 -frames:v $2 -vf scale=720:1280:flags=area $P $3; }
t wpA.mp4 96 sA.mp4; t $N/wpA.mp4 96 nA.mp4; t wpB.mp4 81 sB.mp4; t wpC.mp4 48 sC.mp4; t $N/v_wpX.mp4 87 vX.mp4; t $N/wpX.mp4 87 nX.mp4; t $N/v_wpY.mp4 66 vY.mp4; t $N/wpY.mp4 66 nY.mp4; t $N/v_wpZ.mp4 72 sZ.mp4; t wpE.mp4 24 sE.mp4
printf "file sA.mp4\nfile sB.mp4\nfile sC.mp4\nfile vX.mp4\nfile vY.mp4\nfile sZ.mp4\nfile sE.mp4\nfile sF.mp4\n" > c.txt; sed 's/sA/nA/;s/vX/nX/;s/vY/nY/' c.txt > cn.txt
ffmpeg -y -v error -f concat -i c.txt -i war2.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 224k -shortest -movflags +faststart "/home/claude/WARPATH arrives.mp4"
ffmpeg -y -v error -f concat -i cn.txt -c:v libx264 -crf 23 -maxrate 2200k -bufsize 4400k -g 60 -preset slow -pix_fmt yuv420p -an -movflags +faststart /home/claude/cockpit-commander/art/film/warpath.mp4
