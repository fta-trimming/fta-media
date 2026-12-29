# 使い方: finb.sh 元の動画 出力 冒頭コマ プレゼント開始コマ 場面...
set -e
O=$1;U=$2;S=$3;G=$4;shift 4;D=sg_$U;rm -rf $D;mkdir $D;L="-an -c:v libx264 -qp 0 -preset ultrafast -threads 1 -pix_fmt yuv420p -r 30 -video_track_timescale 30000"
T="setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv"
ffmpeg -v error -y -i $O -vf "trim=end_frame=$S,setpts=PTS-STARTPTS,setsar=1,$T" $L $D/00.mp4
n=1;for k in "$@"; do ffmpeg -v error -y -framerate 30 -i fb/$k/f%04d.png -vf "scale=out_color_matrix=bt709:out_range=tv,setsar=1,format=yuv420p,$T" $L $D/0$n.mp4;n=$((n+1));done
ffmpeg -v error -y -i $O -i $OV -filter_complex "[0:v]trim=start_frame=$G,setpts=PTS-STARTPTS,setsar=1,$T,format=yuv444p[a];[a][1:v]overlay=0:0:format=yuv444,format=yuv420p,$T[v]" -map "[v]" $L $D/0$n.mp4
ls $D/*.mp4 | sed "s/.*\//file '/;s/$/'/" > $D/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $D/l.txt -i $O -map 0:v -map 1:a -c:v libx264 -threads 1 -preset slow -crf 16 -profile:v high -tune film -x264-params keyint=60:rc-lookahead=25 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart $U.mp4
rm -rf $D
ffprobe -v error -select_streams v -show_entries stream=nb_frames,color_transfer:format=duration,size -of csv=p=0 $U.mp4
ffmpeg -v error -y -i $U.mp4 -threads 1 -c:v libx264 -preset medium -crf 23 -maxrate 3000k -bufsize 6000k -pix_fmt yuv420p -c:a copy -movflags +faststart ${U}_miru.mp4
ffmpeg -v error -y -i $U.mp4 -vf "fps=0.5,scale=190:-1,tile=10x3" -frames:v 1 -q:v 3 ${U}_chk.jpg
