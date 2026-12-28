import subprocess,soundfile as sf
from kokoro_onnx import Kokoro
from PIL import Image,ImageDraw,ImageFont
k=Kokoro('/home/claude/kok/kokoro-v1.0.int8.onnx','/home/claude/kok/voices-v1.0.bin')
a,r=k.create("Save One Person. Using the media to save lives, for people who need living organ donors or medical miracles.",voice='af_heart',speed=1.08,lang='en-us')
sf.write('tag.wav',a,r);print('voice',len(a)/r)
im=Image.open('end.png').convert('RGB');bg=im.getpixel((20,20))
logo=im.crop((60,420,1020,780))
o=Image.new('RGB',(1080,1920),bg);o.paste(logo,(60,330));d=ImageDraw.Draw(o)
F=lambda f,s:ImageFont.truetype(f'/usr/share/fonts/truetype/google-fonts/Poppins-{f}.ttf',s)
y=790
for t,f,c in [("Using the media",F('Bold',82),'#142a5c'),("to save lives",F('Bold',82),'#142a5c'),("",F('Bold',20),0),("for people who need",F('Bold',62),'#142a5c'),("living organ donors",F('Bold',72),'#2f8a1c'),("or medical miracles",F('Bold',72),'#2f8a1c'),("",F('Bold',24),0),("saveonepersonnow.org",F('Bold',80),'#c8102e')]:
    if t:d.text((540,y),t,font=f,fill=c,anchor='ma');assert d.textlength(t,font=f)<1000,t
    y+=int(f.size*1.27) if t else f.size
o.save('newend.png')
