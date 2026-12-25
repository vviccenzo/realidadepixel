#!/usr/bin/env bash
# Instala o que o kit precisa (Linux x86_64): bibliotecas do Python e o EffectCraft 0.26.0 oficial em bin/
set -e
cd "$(dirname "$0")"; v=0.26.0; n=effectcraft-$v-linux-x86_64; u=https://github.com/storytold/effectcraft/releases/download/v$v
command -v ffmpeg >/dev/null || { echo "instale o ffmpeg antes"; exit 1; }
python3 -m pip install -q numpy pillow scipy edge-tts || python3 -m pip install -q --break-system-packages numpy pillow scipy edge-tts
if [ ! -x bin/$n/bin/effectcraft-cli ]; then
  mkdir -p bin; cd bin; curl -fsSLO $u/$n.tar.gz; curl -fsSL $u/SHA256SUMS.txt | grep "$n.tar.gz\$" | sha256sum -c -; tar xzf $n.tar.gz; rm $n.tar.gz; cd ..
fi
bin/$n/bin/effectcraft-cli info --empty >/dev/null && echo pronto
