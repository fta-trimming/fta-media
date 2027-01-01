G="-movflags +faststart -color_primaries bt709 -color_trc bt709 -colorspace bt709"
K="00 01 02 03 04 05 06 07 08"
for z in i t; do o=reel; [ $z = t ] && o=reel_yt
I=""; F=""; n=0; for k in $K; do f=c$k.mp4; [ $k = 08 ] && f=c08$z.mp4; I="$I -i $f"; F="$F[$n:v]settb=1/30,setsar=1[x$n];"; n=$((n+1)); done
C=""; for i in $(seq 0 $((n-1))); do C="$C[x$i]"; done
ffmpeg -v error -y $I -i aud$z.wav -filter_complex "$F${C}concat=n=$n:v=1:a=0,fps=30[v]" -map "[v]" -map $n:a -c:v libx264 -b:v 10500k -maxrate 15M -bufsize 20M -preset medium -profile:v high -pix_fmt yuv420p -g 60 -c:a aac -b:a 192k $G $o.mp4 & done; wait
ls -l reel.mp4 reel_yt.mp4
