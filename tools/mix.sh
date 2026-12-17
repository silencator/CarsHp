#!/usr/bin/env bash
# Mix the voice and sound effects into assets/mix.wav. Run from inside a video folder:  bash ../tools/mix.sh
# Voice -> -14 LUFS, SFX -> about 22 dB under the voice (set SFX_DB=-20 ... -26 to change), soft limiter on top.
# Uses fixed volume gains measured with ebur128. Do NOT use ffmpeg loudnorm here: in the finance channel it
# silently dropped the last ~3 s of the voice.
set -euo pipefail
SFX_DB=${SFX_DB:--22}
VOICE=assets/voice.mp3; [ -f assets/voice.wav ] && VOICE=assets/voice.wav   # an edited voice (pauses trimmed) wins
lufs() { ffmpeg -hide_banner -nostats -i "$1" -af ebur128 -f null - 2>&1 | awk '/^ *I:/{v=$2} END{print v}'; }
gv=$(python3 -c "print(round(-14-($(lufs $VOICE)),2))")
if [ -f sfx/sfx.wav ]; then
  gs=$(python3 -c "print(round(-14+($SFX_DB)-($(lufs sfx/sfx.wav)),2))")
  ffmpeg -v error -y -i "$VOICE" -i sfx/sfx.wav -filter_complex \
    "[0:a]aresample=48000,volume=${gv}dB[v];[1:a]aresample=48000,volume=${gs}dB[s];[v][s]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.84:level=false[m]" \
    -map "[m]" -ac 2 -ar 48000 assets/mix.wav
else
  ffmpeg -v error -y -i "$VOICE" -af "aresample=48000,volume=${gv}dB,alimiter=limit=0.84:level=false" -ac 2 -ar 48000 assets/mix.wav
fi
echo "assets/mix.wav: $(lufs assets/mix.wav) LUFS (voice gain ${gv} dB${gs:+, sfx gain ${gs} dB})"
