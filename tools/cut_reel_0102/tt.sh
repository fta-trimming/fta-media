for p in 1 2; do ffmpeg -v error -y -i reel_yt.mp4 -c:v libx265 -b:v 2200k -preset slow -x265-params pass=$p:log-level=error -tag:v hvc1 -pix_fmt yuv420p $([ $p = 1 ] && echo "-an -f mp4 /dev/null" || echo "-c:a aac -b:a 128k -movflags +faststart cut_tt.mp4"); done
ls -l cut_tt.mp4; ffmpeg -i cut_tt.mp4 -i reel_yt.mp4 -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*'
