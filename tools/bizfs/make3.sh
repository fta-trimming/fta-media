set -e; cd /home/claude/bizfs; O=src/orig.mp4; D=seg31; mkdir -p $D
# 映像：冒頭(0-202) / c2 170 / c3 212 / c4 155 / s3 280 / s4 203 / s5 217 / プレゼント(1104-)
seg3d(){ N=$(ls frames/$1 | wc -l); R=$(python3 -c "print($N/$2)"); ffmpeg -v error -y -framerate $R -i frames/$1/f%04d.jpg -loop 1 -t $2 -framerate 30 -i cap/$1.png -filter_complex "[0]framerate=fps=30,trim=end_frame=$3,setpts=PTS-STARTPTS[v];[1]format=rgba,fade=in:st=0:d=0.3:alpha=1[c];[v][c]overlay=0:0:shortest=1,format=yuv444p" -an -c:v libx264 -qp 0 -preset ultrafast $D/$4.mkv; }
ffmpeg -v error -y -i $O -vf "trim=start_frame=0:end_frame=202,setpts=PTS-STARTPTS,format=yuv444p" -an -c:v libx264 -qp 0 -preset ultrafast $D/0.mkv
seg3d c2 5.667 170 1; seg3d c3 7.067 212 2; seg3d c4 5.167 155 3; seg3d s3 9.333 280 4; seg3d s4 6.767 203 5; seg3d s5 7.233 217 6
ffmpeg -v error -y -i $O -vf "trim=start_frame=1104,setpts=PTS-STARTPTS,format=yuv444p" -an -c:v libx264 -qp 0 -preset ultrafast $D/7.mkv
printf "file '%s.mkv'\n" 0 1 2 3 4 5 6 7 > $D/list.txt; ffmpeg -v error -y -f concat -safe 0 -i $D/list.txt -c copy $D/all.mkv
# 音：元の音を切り分け＋新しい声
A(){ ffmpeg -v error -y -i $O -vn -af "atrim=start=$1:end=$2,asetpts=PTS-STARTPTS" -ar 48000 -ac 2 $D/$3.wav; }
N(){ ffmpeg -v error -y -i aud/$1.wav -af "volume=$4dB,alimiter=limit=0.95,adelay=150|150,apad=whole_dur=$2" -ar 48000 -ac 2 -t $2 $D/$3.wav; }
A 0 6.73333 a0; N c2 5.66667 a1 8.9; N c3 7.06667 a2 8.9; N c4 5.16667 a3 8.3; A 13.46667 22.8 a4; A 22.8 29.56667 a5; A 29.56667 36.8 a6; A 36.8 43.47 a7
ffmpeg -v error -y $(for i in 0 1 2 3 4 5 6 7; do echo -n "-i $D/a$i.wav "; done) -filter_complex "concat=n=8:v=0:a=1" $D/aud.wav
ffmpeg -v error -y -i $D/all.mkv -i $D/aud.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -profile:v high -pix_fmt yuv420p -x264-params keyint=60:min-keyint=30 -c:a aac -b:a 192k -shortest -movflags +faststart out_2026-12-31.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 out_2026-12-31.mp4
