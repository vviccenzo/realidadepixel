f=$1; A=/home/user/realidadepixel-acervo; d=$(basename $(dirname $f)); n=$(basename $f .mp4)
ffmpeg -v error -y -threads 2 -i $f -c:v libx264 -threads 2 -preset fast -crf 15 -tune animation -pix_fmt yuv420p -c:a copy -movflags +faststart $A/v/$n.mp4
ffmpeg -v error -y -ss 1.2 -i $f -frames:v 1 -vf "scale=270:480:flags=neighbor" -c:v png $A/c/$n.png
echo "$d $n $(ffprobe -v error -show_entries format=duration -of csv=p=0 $A/v/$n.mp4) $(stat -c %s $A/v/$n.mp4)" >> $A/conv.log
