python3 som.py && ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i som.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest WAS-Reel-lancamento.mp4 && ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames -show_entries format=size,duration -of compact WAS-Reel-lancamento.mp4 && ffmpeg -hide_banner -i WAS-Reel-lancamento.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak:"
T="0.3 1.2 3.25 7.9 9.0 10.5 12.2 13.9 16.2 18.4 19.6 22"; for t in $T; do ffmpeg -y -loglevel error -ss $t -i WAS-Reel-lancamento.mp4 -frames:v 1 -vf scale=360:-1 s_$t.png; done; python3 -c "
from PIL import Image
v='$T'.split();S=Image.new('RGB',(2172,1284))
for n,t in enumerate(v): S.paste(Image.open(f's_{t}.png'),(n%6*362,n//6*642))
S.save('conf.png')"
