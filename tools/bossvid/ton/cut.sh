# tnW = 0 to 9.4 s, one shot that never cuts (GEAUX, Jan 1: two cuts between near-identical cloud pictures read as skips); then D to G
cd /home/claude/ton; P="-c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p"; N=../worlds/np
t(){ ffmpeg -y -v error -i $1 -frames:v $2 -vf scale=720:1280:flags=area $P $3; }
t $N/tnW.mp4 282 sW.mp4; t $N/n_tnW.mp4 282 nW.mp4; [ -f sD.mp4 ] || { t $N/tnD.mp4 99 sD.mp4; t $N/tnE.mp4 45 sE.mp4; t $N/tnF.mp4 33 sF.mp4; python3 tape.py; }
for q in W D E F G; do echo "file s$q.mp4"; done > c.txt; sed 's/sW/nW/' c.txt > cn.txt
ffmpeg -y -v error -f concat -i c.txt -i ton.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 224k -shortest -movflags +faststart "/home/claude/TONITRUS arrives.mp4"
ffmpeg -y -v error -f concat -i cn.txt -c:v libx264 -crf 23 -maxrate 2200k -bufsize 4400k -g 60 -preset slow -pix_fmt yuv420p -an -movflags +faststart np.mp4; ffmpeg -y -v error -i ton_noeng.wav -b:a 160k np.mp3
