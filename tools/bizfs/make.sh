set -e
cd /home/claude/bizfs; mkdir -p seg
O=src/orig.mp4
ffmpeg -v error -y -i $O -vf "trim=start_frame=0:end_frame=202,setpts=PTS-STARTPTS,format=yuv444p" -an -c:v libx264 -qp 0 -preset ultrafast seg/1.mkv
ffmpeg -v error -y -i $O -vf "trim=start_frame=1104,setpts=PTS-STARTPTS,format=yuv444p" -an -c:v libx264 -qp 0 -preset ultrafast seg/6.mkv
for p in "s2 2 6.733 202" "s3 3 9.333 280" "s4 4 6.767 203" "s5 5 7.233 217"; do set -- $p
 N=$(ls frames/$1 | wc -l); R=$(python3 -c "print($N/$3)")
 ffmpeg -v error -y -framerate $R -i frames/$1/f%04d.jpg -loop 1 -t $3 -framerate 30 -i cap/$1.png -filter_complex "[0]framerate=fps=30,trim=end_frame=$4,setpts=PTS-STARTPTS[v];[1]format=rgba,fade=in:st=0:d=0.3:alpha=1[c];[v][c]overlay=0:0:shortest=1,format=yuv444p" -an -c:v libx264 -qp 0 -preset ultrafast seg/$2.mkv
done
printf "file '%s.mkv'\n" 1 2 3 4 5 6 > seg/list.txt
ffmpeg -v error -y -f concat -safe 0 -i seg/list.txt -c copy seg/all.mkv
ffmpeg -v error -y -i seg/all.mkv -i $O -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -profile:v high -pix_fmt yuv420p -x264-params keyint=60:min-keyint=30 -c:a aac -b:a 192k -shortest -movflags +faststart out_2026-12-31.mp4
for s in 1 2 3 4 5 6; do ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 seg/$s.mkv; done
ffprobe -v error -show_entries format=duration -of csv=p=0 out_2026-12-31.mp4
