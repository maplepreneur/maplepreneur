"""Build three editable Canva import files from a local copy of the seasonal media."""
from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Pt,Emu
from pptx.enum.text import MSO_ANCHOR,MSO_AUTO_SIZE,PP_ALIGN
import subprocess as sp,sys,tempfile
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('kit')
creator=Path(sys.argv[2]) if len(sys.argv)>2 else Path('video')
out=Path('Social');out.mkdir(exist_ok=True)
posts={
'Christmas':('FF6188','231B2C','Year in review','What I’ll','keep.','The parts of this year worth repeating.','My year','in code'),
'Winter':('78DCE8','181D36','Deep work','A quiet','hour.','One task before the inbox opens.','Protect','your focus'),
'Spring':('AB9DF2','2B2036','Side projects','Start','small.','The first version can fit on one page.','Build it','in a day'),
'Summer':('A9DC76','142C2B','Automation','Take Friday','off.','Three jobs my bots can do without me.','Bots on','lake time'),
'Autumn':('FC9867','311D2A','Dev log','What','shipped?','The fixes that mattered this month.','My fall','toolkit')}
white='FCFCFA'
def u(x):return Emu(round(x*9525))
def text(line,x,y,w,size,colour=white,italic=False,bold=False):
    assert x+w<=W and y+size<H
    box=s.shapes.add_textbox(u(x),u(y),u(w),u(size*1.28))
    box.name=line
    f=box.text_frame
    f.margin_top=f.margin_left=f.margin_bottom=f.margin_right=0;f.word_wrap=False;f.vertical_anchor=MSO_ANCHOR.MIDDLE
    f.auto_size=MSO_AUTO_SIZE.NONE
    p=f.paragraphs[0];p.alignment=PP_ALIGN.LEFT;p.space_before=Pt(0);p.space_after=Pt(0)
    r=p.add_run();r.text=line;f=r.font;f.name='Dank Mono';f.size=Pt(size*.75);f.italic=italic;f.bold=bold;f.color.rgb=RGBColor.from_string(colour)
def pic(path,x,y,w,h,caption):
    shape=s.shapes.add_picture(str(path),u(x),u(y),u(w),u(h));shape.name=caption
for name,W,H in [('X',1600,900),('LinkedIn',1080,1350),('YouTube',1280,720)]:
    doc=Presentation()
    doc.slide_width=u(W);doc.slide_height=u(H)
    doc.core_properties.author='Maplepreneur'
    doc.core_properties.title='Maplepreneur • Five seasons on '+name
    doc.core_properties.comments='Five reusable layouts for Canada at the lake.'
    for k,(accent,bg,section,a,b,tag,ta,tb) in posts.items():
        s=doc.slides.add_slide(doc.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=RGBColor.from_string(bg)
        prefix='Maple-'+k+'-'
        if name=='YouTube':
            pic(creator/k/(prefix+'Title-Blank.png'),0,0,W,H,'Lake and channel signature')
            text(ta,75,218,820,109,white,False,True)
            text(tb,75,351,820,108,accent,True)
        else:
            portrait=name=='LinkedIn'
            margin=72 if portrait else 88
            pic(root/k/(prefix+'Leaf.png'),margin,58 if portrait else 72,68,68,'Seasonal maple leaf')
            text('Maplepreneur',margin+80,71 if portrait else 85,475,32)
            text('// '+section.upper(),margin,193 if portrait else 234,644,26,'FFD866')
            fs=123 if portrait else 101
            text(a,margin-4,244 if portrait else 287,910 if portrait else 738,fs,white,False,True)
            text(b,margin-4,388 if portrait else 407,910 if portrait else 738,fs,accent,True)
            text(tag,margin,596 if portrait else 604,930 if portrait else 704,31 if portrait else 27,'E6E2E7')
            if portrait:
                with tempfile.TemporaryDirectory() as td:
                    f=Path(td)/'landscape.png'
                    sp.run(['magick',str(root/k/(prefix+'Desktop.png')),'-resize','1440x810!',str(f)],check=True)
                    pic(f,0,742.5,1080,607.5,'The lake in '+k)
                text('@Maplepreneur',margin,668,420,24,accent)
            else:
                text('@Maplepreneur',margin,782,460,24,accent)
                with tempfile.TemporaryDirectory() as td:
                    f=Path(td)/'right.png'
                    sp.run(['magick',str(root/k/(prefix+'Desktop.png')),'-crop','1848x2160+1840+0','+repage','-resize','1155x1350!',str(f)],check=True)
                    pic(f,830,0,770,900,'The cabin in '+k)
    doc.save(out/f'Maplepreneur - Seasons - {name}.pptx')
