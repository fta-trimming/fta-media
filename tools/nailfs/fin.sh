for w in a b; do d=2026-12-31; [ $w = b ] && d=2027-01-02
ffmpeg -v error -y -framerate 30 -i fr_$w/f%04d.png -i ../$w.wav -filter_complex "[1:a]aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11,apad,aresample=48000[a]" -map 0:v -map "[a]" -shortest -c:v libx264 -preset slow -crf 16 -profile:v high -tune film -x264-params keyint=60 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $d.mp4
ffprobe -v error -show_entries stream=width,height,nb_frames:format=duration,size,bit_rate -of csv=p=0 $d.mp4; ffmpeg -i $d.mp4 -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1
ffmpeg -v error -y -i $d.mp4 -vf "fps=0.75,scale=190:-1,tile=9x3" -frames:v 1 -q:v 3 chk_$w.jpg; done
