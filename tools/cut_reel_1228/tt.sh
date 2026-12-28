P="-c:v libx265 -b:v 1040k -preset medium -tag:v hvc1 -pix_fmt yuv420p"
ffmpeg -v error -y -i reel_yt.mp4 $P -x265-params pass=1:log-level=error -an -f mp4 /tmp/n.mp4 && ffmpeg -v error -y -i reel_yt.mp4 $P -x265-params pass=2:log-level=error -c:a aac -b:a 96k -movflags +faststart cut_tt.mp4
ls -l cut_tt.mp4; ffmpeg -hide_banner -i cut_tt.mp4 -i reel_yt.mp4 -lavfi ssim -f null - 2>&1 | grep SSIM; echo done
