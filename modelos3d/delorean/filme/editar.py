"""Edição da curta no EffectCraft: python editar.py <pasta dos quadros> <som.wav> <saida.mp4> [largura do quadro]
Gera <saida>.ecproj (abre no editor, com uma camada por corte) e renderiza. Precisa de ../../../edit-kit/instala.sh editor"""
import sys, os, glob, json, subprocess
AQ = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(AQ, '..', '..', '..', 'edit-kit')
Q, SOM, OUT = map(os.path.abspath, sys.argv[1:4]); L = int(sys.argv[4]) if len(sys.argv) > 4 else 1080
EC = os.environ.get('EFFECTCRAFT') or sorted(glob.glob(K + '/bin/*/bin/effectcraft-cli') + glob.glob(AQ + '/effectcraft-*/effectcraft-cli.exe'))[0]
f = lambda n: n / 24
DUR = [('Roda', 60), ('Lanternas', 36), ('Lateral', 36), ('Frente', 36), ('Mostradores', 48), ('Velocimetro 55', 24), ('Capacitor', 72), ('Turbina', 60), ('Carro', 60), ('Corte roda', 11), ('Corte capacitor', 8), ('Corte 86', 8), ('Corte turbina', 7), ('Corte raios', 7), ('Corte 87', 7), ('OITENTA E OITO', 12), ('Clarao', 24), ('Fogo', 84)]
CT = []; a = 0
for n, d in DUR: CT.append(dict(n=n, a=f(a), b=f(a + d))); a += d
D = f(a); B = 1.035        # folga da borda para a tremida
JS = """
var P=app.project, CT=%s, D=%s, W=1080, H=1920, E=%s;
var io=new ImportOptions(new File(%s)); io.sequence=true; var seq=P.importFile(io); seq.mainSource.conformFrameRate=24;
var som=P.importFile(new ImportOptions(new File(%s)));
var c=P.items.addComp("Curta 88",W,H,1,D,24);
var cam=c.layers.addNull(D); cam.name="CAMERA"; cam.property("Anchor Point").setValue([0,0]); cam.property("Position").setValue([W/2,H/2]);
// tremida nas batidas; cresce no trecho de cortes rápidos
cam.property("Position").expression="var h=[[2.67,7],[18,13],[18.458,10],[18.792,8],[19.125,12],[19.417,14],[19.708,10],[20,5],[21.16,46]],a=0; for(var i=0;i<h.length;i++){var d=time-h[i][0]; if(d>=0&&d<1.3) a=Math.max(a,h[i][1]*Math.exp(-d*(h[i][1]>40?3.2:9)));} seedRandom(Math.round(time*24),true); [540+random(-1,1)*a,960+random(-1,1)*a]";
for(var i=0;i<CT.length;i++){ var k=CT[i], l=c.layers.add(seq,D); l.name=(i+1)+" "+k.n; l.startTime=0; l.inPoint=k.a; l.outPoint=k.b; l.property("Anchor Point").setValue([seq.width/2,seq.height/2]);
  l.parent=cam; l.property("Position").setValue([0,0]); var s=l.property("Scale"); var e=E;
  if(i>=9&&i<=15){ s.setValueAtTime(k.a,[e*1.10,e*1.10]); s.setValueAtTime(Math.min(k.b,k.a+0.25),[e*1.005,e*1.005]); } else if(i==5){ s.setValueAtTime(k.a,[e,e]); s.setValueAtTime(k.b,[e*1.06,e*1.06]); } else s.setValue([e,e]); }
function adj(n,a,b){ var l=c.layers.addSolid([0,0,0],n,W,H,1,D); l.adjustmentLayer=true; l.name=n; l.inPoint=a; l.outPoint=b; return l; }
function fx(l,m){ return l.property("ADBE Effect Parade").addProperty(m); }
var g=adj("COR",0,D), lv=fx(g,"ADBE Easy Levels2"); lv.property("Gamma").setValue(1.10); var un=fx(g,"ADBE Unsharp Mask2"); un.property("Amount").setValue(%s); un.property("Radius").setValue(1.6);
var b=adj("BRILHO",15.5,21.5), q=fx(b,"ADBE Glo2"); q.property("Glow Threshold").setValue(72); q.property("Glow Radius").setValue(48); q.property("Glow Intensity").setValue(.22);
var hs=[18,18.458,19.125,19.417,20.5];
for(var i=0;i<hs.length;i++){ var a=hs[i], l=adj("CROMATICA "+a,a,a+.29), x=fx(l,"ec.vr.chromaticaberrations"), r=x.property("Aberration (Red)"), z=x.property("Aberration (Blue)"); r.setValueAtTime(a,8); r.setValueAtTime(a+.29,0); z.setValueAtTime(a,-8); z.setValueAtTime(a+.29,0); }
var l=adj("ZOOM DO SALTO",20.75,21.25), x=fx(l,"ec.blur.ccradial"); x.property(%s).setValueAtTime(20.75,0); x.property(%s).setValueAtTime(21.2,34);
c.layers.add(som); c.openInViewer();
writeLn(c.numLayers+" camadas, "+seq.width+"x"+seq.height+", "+seq.duration+" s");
"""
prim = sorted(glob.glob(Q + '/q?????.png'))[0]; proj = os.path.splitext(OUT)[0] + '.ecproj'; js = proj + '.jsx'
open(js, 'w', encoding='utf-8').write(JS % (json.dumps(CT), D, 1080 / L * 100 * B, json.dumps(prim.replace(os.sep, '/')), json.dumps(SOM.replace(os.sep, '/')), 45 if L < 1080 else 20, json.dumps('Amount'), json.dumps('Amount')))
r = subprocess.run([EC, 'script', js, '--empty', '--save-as', proj], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.stdout, r.stderr); r.check_returncode(); os.remove(js)
subprocess.run([EC, 'render', '--project', proj, '--comp', 'Curta 88', '--format', 'h264', '--bitrate', '14000', '--resolution', 'full', '--out', OUT], check=True)
