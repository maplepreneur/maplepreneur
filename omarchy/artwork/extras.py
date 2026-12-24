"""Extra 16px symbols. Run after sky.py, radio.py and status.py."""
from pathlib import Path
from PIL import Image,ImageDraw
import shutil
root=Path(__file__).resolve().parent
dest=root/'art'
dest.mkdir(exist_ok=True)
for folder in ('sky','radio','status'):
 for f in (root/folder).glob('*.png'):
  if Image.open(f).size==(16,16):shutil.copyfile(f,dest/f.name)
p=dict(k='#1B1524',x='#4D4165',l='#8577AE',i='#FFFBE1',w='#FCFCFA',a='#AB9DF2',u='#7053A3',b='#514283',c='#78DCE8',s='#D7FFFF',t='#39ABC2',d='#296480',r='#FF6188',h='#FFBDCB',v='#BF365E',j='#84284C',o='#FC9867',y='#FFD866',g='#A9DC76',m='#509559')
def pic(name,rows):
 im=Image.new('RGBA',(16,16))
 for y,row in enumerate(rows.split()):
  assert len(row)<=16,(name,row)
  for x,key in enumerate(row):
   if key!='.':im.putpixel((x,y),tuple(bytes.fromhex(p[key][1:]))+(255,))
 im.save(dest/(name+'.png'))
pic('tile','''
................
..kkkkkkkkkkkk..
.kiiiiiikkssssk.
.kiyyyyokkscctk.
.kyyyyookkccttk.
.kyyyyookkttttk.
.kyyyyoikkddddk.
.kyyyyookkkkkkk.
.kyyyyookkkkkkk.
.kyyyyoikkaaaak.
.kyyyooikkauuuk.
.kyyooookkuuubk.
.kooooookkbbbwk.
.kvvvvvvkkbbbbk.
..kkkkkkkkkkkk..
................''')
pic('floating','''
................
....kkkkkkkkkk..
...ksssssssssck.
...kccccccccctk.
...kcttttttttdk.
...kcttttttttdk.
.kkkkkkkkkkttdk.
khhhhhhhhhhkddk.
khrrrrrrrrvkkk..
krrrrrrrrrvk....
krrrrrrrrrvk....
krrrrrrrrvvk....
kvvvvvvvvvjk....
.kkkkkkkkkk.....
................
................''')
pic('scrolling','''
................
......kkkk......
....kksiiikk....
...kscccccctk...
..ksccctttttdk..
..kccktitktddk..
.kcskititiktddk.
.kcktkiiiitktdk.
.kcktkiiiitktdk.
.ktckititiktddk.
..kttktitktddk..
..kdttttttdddk..
...kddddddddk...
....kkddddkk....
......kkkk......
................''')
pic('agent','''
......kkk.......
......kyk.......
......kok.......
..kkkkkxkkkkkk..
.kwwssscccccctk.
.ksccccttttttdk.
.kckkkkkkkkkktk.
kkckxccxxxxckdkk
kckkxssxxsskktck
ktkkxccxxcckkdtk
kkckkkkkkkkkkdkk
.ksssscccccctdk.
.ktccccccccttdk.
..kddddddddddk..
...kkkkkkkkkk...
................''')
pic('windscribe','''
.....kkkkkk.....
...kksssscckk...
..kssccccccttk..
.ksscccctttttdk.
.kcctttttttttdk.
kswwttwwwwttwwdk
kcwwttwwwwttwwdk
kctwwtwwwwtwwtdk
kctwwwwttwwwwtdk
ktttwwwttwwwtddk
.ktttwwttwwtddk.
.kdttttttttdddk.
..kddddddddddk..
...kkddddddkk...
.....kkkkkk.....
................''')
def alert(name,base,kind):
 im=Image.open(dest/(base+'.png')).convert('RGBA'); pen=ImageDraw.Draw(im)
 pen.rectangle((9,8,15,15),fill=p['k']);pen.rectangle((10,9,14,14),fill=p['g' if kind=='ok' else 'r'])
 if kind=='ok':pen.line([(10,12),(11,13),(14,10)],fill=p['k'],width=1)
 else:
  pen.line((12,9,12,11),fill=p['k']);pen.point((12,13),fill=p['k'])
 im.save(dest/(name+'.png'))
alert('windscribe-alert','windscribe','alert')
alert('windscribe-on','windscribe','ok')
alert('agent-alert','agent','alert')
im=Image.open(dest/'windscribe.png').convert('RGBA')
for y in range(16):
 for x in range(16):
  r,g,b,a=im.getpixel((x,y))
  if a and b>100 and r<220:im.putpixel((x,y),(round(r*.38+47),round(g*.37+40),round(b*.46+53),255))
im.save(dest/'windscribe-off.png')
im=Image.open(dest/'wifi1.png')
ImageDraw.Draw(im).rectangle((7,13,8,14),fill=p['o'])
im.save(dest/'wifi-weak.png')
im=Image.open(dest/'volume1.png')
ImageDraw.Draw(im).rectangle((9,0,15,15),fill=(0,0,0,0))
im.save(dest/'silent.png')
for i in range(1,5):
 im=Image.open(dest/'headphones.png')
 draw=ImageDraw.Draw(im)
 draw.rectangle((7,14-2*i,8,13),fill=p['r' if i==4 else 'y'])
 im.save(dest/f'phones{i}.png')
for level in range(11):
 im=Image.open(dest/f'battery{level}.png')
 d=ImageDraw.Draw(im)
 d.rectangle((9,0,15,6),fill=p['k']);d.rectangle((10,1,11,5),fill=p['c']);d.rectangle((13,1,14,5),fill=p['c'])
 im.save(dest/f'hold{level}.png')
for n in ['1Password','Chrome','Discord','Signal','Slack','Steam','Spotify','Docker','OBSStudio','BattleNet','Obsidian','Zoom','WhatsApp','T3CodeBadge','WebBrowser','Firefox','Thunderbird','Desktop','LocalSend','Hex','Windscribe','Gmail','VitePlus','GitHub','JetBrainsToolbox','Power','Chat','Telegram','Folder','GoogleDrive','Notes','TaskList','X','Todoist','Windscribe','AI','Webflow','Notion','YouTubeMusic','Kimi','Gemini','Gemini','GooglePhotos','MapleLeafs','FileManager','Cloud','ChatGPT','Codex','Clipboard','Video','Camera','YouTube','Keyboard','Mail','Terminal','RubyMine','Chromium','Grok','GrokBuild','GrokBot','VLC','ChatGPT','Cursor','VSCode','XBox','Xbox']:
 f=root.parents[1]/'icons/PNG'/('Maple-'+n+'.png')
 if f.exists():Image.open(f).convert('RGBA').resize((32,32), Image.Resampling.NEAREST).save(dest/('app-'+n+'.png'))
