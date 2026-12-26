#!/usr/bin/env bash
# Instala o que o kit precisa no Linux. O EffectCraft (editor) e opcional: ./instala.sh editor
set -e
cd "$(dirname "$0")"; v=0.26.0; n=effectcraft-$v-linux-x86_64; u=https://github.com/storytold/effectcraft/releases/download/v$v
command -v ffmpeg >/dev/null || { echo "instale o ffmpeg antes"; exit 1; }
python3 -m pip install -q numpy pillow scipy edge-tts opencv-python-headless || python3 -m pip install -q --break-system-packages numpy pillow scipy edge-tts opencv-python-headless
[ "$1" = editor ] || { echo "pronto: python3 gerar.py"; exit 0; }
if [ ! -x bin/$n/bin/effectcraft-cli ]; then
  mkdir -p bin; cd bin; curl -fsSLO $u/$n.tar.gz; curl -fsSL $u/SHA256SUMS.txt | grep "$n.tar.gz\$" | sha256sum -c -; tar xzf $n.tar.gz; rm $n.tar.gz; cd ..
fi
bin/$n/bin/effectcraft-cli info --empty >/dev/null && echo pronto
