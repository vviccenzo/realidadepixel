# folha de contato de quadros soltos, em paralelo: bash folha.sh saida.png t1 t2 ...
o=$1; shift; rm -rf stills/f*.png; printf '%s\n' "$@" | xargs -P4 -n4 sh -c 'python3 ep_transformers.py --frames $(echo "$@" | tr " " ,)' _
python3 - "$o" <<'P'
import sys,glob; from PIL import Image
f=sorted(glob.glob('stills/f*.png')); n=7; c=Image.new('RGB',(n*216,((len(f)+n-1)//n)*300))
for i,p in enumerate(f): c.paste(Image.open(p).resize((216,384),0).crop((0,30,216,330)),(i%n*216,i//n*300))
c.save(sys.argv[1])
P
