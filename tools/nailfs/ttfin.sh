v=$1; o=tt/$2.mp4
for p in 1 2; do [ $p = 1 ] && X="-an -f mp4 /dev/null" || X="-c:a aac -b:a 192k -movflags +faststart $o"
ffmpeg -v error -y -framerate 30 -i tt/f$v/f%04d.png -i tt/$v.wav -map 0:v $( [ $p = 2 ] && echo "-map 1:a -af aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11,apad,aresample=48000 -shortest" ) -c:v libx265 -preset medium -threads 2 -b:v 4000k -pix_fmt yuv420p -tag:v hvc1 -x265-params pass=$p:stats=tt/x$v.log:log-level=error $X; done
ffprobe -v error -show_entries stream=width,height,nb_frames:format=duration,size -of csv=p=0 $o
ffmpeg -framerate 30 -i tt/f$v/f%04d.png -i $o -lavfi "[0]format=yuv420p[a];[1]format=yuv420p[b];[a][b]ssim" -f null - 2>&1 | grep -o "All:[0-9.]*"; ffmpeg -i $o -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1
