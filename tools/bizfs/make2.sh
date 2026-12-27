# bash make2.sh <orig> <out> <hookEndFrame> <giftStartFrame> "<scene seg> <secs> <frames>" ...
set -e; cd /home/claude/bizfs; O=$1; OUT=$2; H=$3; G=$4; shift 4; D=seg_$(basename $OUT .mp4); mkdir -p $D
ffmpeg -v error -y -i $O -vf "trim=start_frame=0:end_frame=$H,setpts=PTS-STARTPTS,format=yuv444p" -an -c:v libx264 -qp 0 -preset ultrafast $D/0.mkv
echo "file '0.mkv'" > $D/list.txt; i=1
for p in "$@"; do set -- $p; N=$(ls frames/$1 | wc -l); R=$(python3 -c "print($N/$2)")
 ffmpeg -v error -y -framerate $R -i frames/$1/f%04d.jpg -loop 1 -t $2 -framerate 30 -i cap/$1.png -filter_complex "[0]framerate=fps=30,trim=end_frame=$3,setpts=PTS-STARTPTS[v];[1]format=rgba,fade=in:st=0:d=0.3:alpha=1[c];[v][c]overlay=0:0:shortest=1,format=yuv444p" -an -c:v libx264 -qp 0 -preset ultrafast $D/$i.mkv
 echo "file '$i.mkv'" >> $D/list.txt; i=$((i+1)); done
ffmpeg -v error -y -i $O -vf "trim=start_frame=$G,setpts=PTS-STARTPTS,format=yuv444p" -an -c:v libx264 -qp 0 -preset ultrafast $D/9.mkv; echo "file '9.mkv'" >> $D/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $D/list.txt -c copy $D/all.mkv
ffmpeg -v error -y -i $D/all.mkv -i $O -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -profile:v high -pix_fmt yuv420p -x264-params keyint=60:min-keyint=30 -c:a aac -b:a 192k -shortest -movflags +faststart $OUT
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT
