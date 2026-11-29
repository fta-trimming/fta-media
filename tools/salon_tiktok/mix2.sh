#!/bin/bash
# 11/29 藤原さん「この前の投稿の音声が割れていた」→ 音量は2回測って「一定の倍率」で上げる（loudnorm linear）。小刻みに音量を上下させない。上限 -2dBTP。
set -e
IN="$1"; MP3="$2"; OUT="$3"; T=$(mktemp -d)
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
ffmpeg -v error -y -stream_loop -1 -i "$MP3" -t "$D" -af "volume=-6dB,afade=t=out:st=$(python3 -c "print(max(0,$D-2))"):d=2" -ar 48000 -ac 2 -c:a pcm_f32le "$T/bgm.wav"
# 声と曲を混ぜる（声の間は曲を下げる）。32bit float のまま扱う
ffmpeg -v error -y -i "$IN" -i "$T/bgm.wav" -filter_complex \
 "[0:a]aresample=48000,aformat=sample_fmts=flt:channel_layouts=stereo,asplit=2[v][sc];[1:a]aformat=sample_fmts=flt,highpass=f=90,volume=0.16[b];[b][sc]sidechaincompress=threshold=0.012:ratio=8:attack=25:release=600[bd];[v][bd]amix=inputs=2:normalize=0[a]" \
 -map "[a]" -c:a pcm_f32le "$T/mix.wav"
J=$(ffmpeg -hide_banner -i "$T/mix.wav" -af loudnorm=I=-16:TP=-2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i "$IN" -i "$T/mix.wav" -map 0:v -map 1:a -c:v copy \
 -af "loudnorm=I=-16:TP=-2:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" \
 -c:a aac -b:a 256k -movflags +faststart "$OUT"
rm -rf "$T"; echo "ok $OUT"
