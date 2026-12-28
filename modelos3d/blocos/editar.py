"""Edição no EffectCraft: python editar.py <pasta dos quadros> <som.wav> <saida.mp4> [largura do quadro]. Grava também o .ecproj."""
import sys, os, glob, json, subprocess
AQ = os.path.dirname(os.path.abspath(__file__)); Q, SOM, OUT = map(os.path.abspath, sys.argv[1:4]); L = int(sys.argv[4]) if len(sys.argv) > 4 else 720; D = 6.2
EC = os.environ.get('EFFECTCRAFT') or sorted(glob.glob(AQ + '/../../edit-kit/bin/*/bin/effectcraft-cli'))[0]
JS = """
var P=app.project,W=1080,H=1920,D=%s,E=%s; var io=new ImportOptions(new File(%s)); io.sequence=true; var seq=P.importFile(io); seq.mainSource.conformFrameRate=30; var som=P.importFile(new ImportOptions(new File(%s)));
var c=P.items.addComp("Remo de blocos",W,H,1,D,30); var cam=c.layers.addNull(D); cam.name="CAMERA"; cam.property("Anchor Point").setValue([0,0]); cam.property("Position").setValue([W/2,H/2]);
cam.property("Position").expression="var h=[[1.55,9],[3.3,40],[3.93,26],[5.22,14]],a=0; for(var i=0;i<h.length;i++){var d=time-h[i][0]; if(d>=0&&d<.8) a=Math.max(a,h[i][1]*Math.exp(-d*8));} seedRandom(Math.round(time*30),true); [540+random(-1,1)*a,960+random(-1,1)*a]";
var z=cam.property("Scale"), k=[[3.27,100],[3.334,109],[3.49,102],[3.9,100],[3.967,105],[4.2,100],[5.2,100],[5.267,106],[5.5,100]]; for(var i=0;i<k.length;i++) z.setValueAtTime(k[i][0],[k[i][1],k[i][1]]);
var l=c.layers.add(seq,D); l.name="Quadros"; l.property("Anchor Point").setValue([seq.width/2,seq.height/2]); l.parent=cam; l.property("Position").setValue([0,0]); l.property("Scale").setValue([E,E]);
function adj(n,a,b){ var l=c.layers.addSolid([0,0,0],n,W,H,1,D); l.adjustmentLayer=true; l.name=n; l.inPoint=a; l.outPoint=b; return l; }
function fx(l,m){ return l.property("ADBE Effect Parade").addProperty(m); }
var u=fx(adj("NITIDEZ",0,D),"ADBE Unsharp Mask2"); u.property("Amount").setValue(35); u.property("Radius").setValue(1.6);
var x=fx(adj("ZOOM DA PANCADA",3.3,3.5),"ec.blur.ccradial"); x.property("Amount").setValueAtTime(3.3,16); x.property("Amount").setValueAtTime(3.48,0);
var hs=[3.3,3.934]; for(var i=0;i<hs.length;i++){ var a=hs[i],y=fx(adj("CROMATICA "+(i+1),a,a+.25),"ec.vr.chromaticaberrations"),r=y.property("Aberration (Red)"),b=y.property("Aberration (Blue)"); r.setValueAtTime(a,7); r.setValueAtTime(a+.25,0); b.setValueAtTime(a,-7); b.setValueAtTime(a+.25,0); }
c.layers.add(som); c.openInViewer(); writeLn(c.numLayers+" camadas, "+seq.duration+" s");
"""
prim = sorted(glob.glob(Q + '/q?????.png'))[0]; proj = os.path.splitext(OUT)[0] + '.ecproj'; js = proj + '.jsx'
open(js, 'w', encoding='utf-8').write(JS % (D, 1080 / L * 104, json.dumps(prim.replace(os.sep, '/')), json.dumps(SOM.replace(os.sep, '/'))))
r = subprocess.run([EC, 'script', js, '--empty', '--save-as', proj], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.stdout, r.stderr); r.check_returncode(); os.remove(js)
subprocess.run([EC, 'render', '--project', proj, '--comp', 'Remo de blocos', '--format', 'h264', '--bitrate', '16000', '--resolution', 'full', '--out', OUT], check=True)
