G="-movflags +faststart -color_primaries bt709 -color_trc bt709 -colorspace bt709"
for z in i t; do o=reel; [ $z = t ] && o=reel_yt
I=""; F=""; n=0; for k in 00 01 02 03 04 05 06 07 08 09 10 11$z; do I="$I -i c$k.mp4"; F="$F[$n:v]settb=1/30,setsar=1[x$n];"; n=$((n+1)); done
C=""; for i in $(seq 0 11); do C="$C[x$i]"; done
ffmpeg -v error -y $I -i aud.wav -filter_complex "$F${C}concat=n=12:v=1:a=0,fps=30[v]" -map "[v]" -map 12:a -c:v libx264 -b:v 10500k -maxrate 15M -bufsize 20M -preset medium -profile:v high -pix_fmt yuv420p -g 60 -c:a aac -b:a 192k $G $o.mp4; done
