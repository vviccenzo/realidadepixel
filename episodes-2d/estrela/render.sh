# render completo: 4 partes em paralelo, checagens, mix e medição
set -e
V=../../tools/voz/voz.py
python3 make_audio.py & 
i=0; for r in "0 26" "26 52" "52 78" "78 END"; do python3 ep_estrela.py $r p$i & i=$((i+1)); done; wait
for i in 0 1 2 3; do echo "file '$PWD/p$i.mp4'"; done > lista.txt
ffmpeg -y -v error -f concat -safe 0 -i lista.txt -c copy video.mp4; rm lista.txt
python3 -c "import pickle;pickle.dump(sum((pickle.load(open(f'p{i}.pkl','rb')) for i in range(4)),[]),open('video.pkl','wb'))"
python3 checks.py
python3 $V mix --voz voz/voz.wav --musica musica.wav --sfx sfx.wav --musica-db -19 --saida mix.wav | tail -n 1
python3 $V mux video.mp4 mix.wav --saida estrela-da-morte-narrado.mp4 | tail -n 1; python3 $V medir estrela-da-morte-narrado.mp4 | tail -n 1
