# cria a pasta de um episódio a partir da base do titanic: bash novo_ep.sh pasta modulo saida  (roteiro em pasta/voz/roteiro.txt)
set -e
mkdir -p $1/voz; cd titanic; cp aliens*.py checks.py ep.py epsm.py kit.py musica2.py novo.py padrao2.py poses.py px.py remo.py rig.py rigsm.py som2.py font.json comum.py objetos.py eventos.py audio_base.py folha.sh render.sh ../$1/; cd ../$1
sed -i "s/ep_titanic/$2/g" folha.sh render.sh; sed -i "s/titanic-narrado/$3-narrado/g" render.sh
cd voz; python3 ../../../tools/voz/voz_edge.py tts roteiro.txt --rate=+15% --respiro 0.35 --cauda 1.2 --saida voz.wav --proxy "$HTTPS_PROXY" 2>&1 | tail -n 9; cp words.json scenes.json ..; cd ..
python3 -c "
import json
for w in json.load(open('words.json')): print(round(w['t0'],1),w['w'],end=' | ')"
