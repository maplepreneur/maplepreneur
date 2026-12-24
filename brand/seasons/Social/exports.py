"""Render the editable social layouts with Dank Mono, and add 12 second lake loops."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
import sys, tempfile, subprocess as sp
from io import BytesIO
root=Path(sys.argv[1]);fonts=Path(sys.argv[2])
for face in ['Bold','Regular','Italic']:pdfmetrics.registerFont(TTFont(face,str(fonts/f'DankMono-{face}.ttf')))
for n in ['X','LinkedIn','YouTube']:
    doc=Presentation(str(Path('Social')/f'Maplepreneur - Seasons - {n}.pptx'))
    W,H=doc.slide_width//9525,doc.slide_height//9525
    for s,k in zip(doc.slides,['Christmas','Winter','Spring','Summer','Autumn']):
        path=Path('Social')/k;path.mkdir(exist_ok=True)
        base=path/f'Maple-{k}-{n}'
        with tempfile.TemporaryDirectory() as td:
            tmp=Path(td)
            page=canvas.Canvas(str(tmp/'view.pdf'),pagesize=(W,H),invariant=True)
            page.setFillColor(HexColor('#'+str(s.background.fill.fore_color.rgb)));page.rect(0,0,W,H,fill=True,stroke=False)
            for shape in s.shapes:
                x,y,w,h=[i/9525 for i in (shape.left,shape.top,shape.width,shape.height)]
                if shape.shape_type==MSO_SHAPE_TYPE.PICTURE:
                    layer=tmp/f'{shape.shape_id}.png';layer.write_bytes(shape.image.blob)
                    page.drawImage(str(layer),x,H-y-h,w,h,mask='auto')
                    continue
                font=shape.text_frame.paragraphs[0].runs[0].font
                sz=font.size.pt/.75
                face='Bold' if font.bold else 'Italic' if font.italic else 'Regular'
                assert pdfmetrics.stringWidth(shape.text,face,sz)<=w,(k,n,shape.text,w)
                page.setFont(face,sz)
                page.setFillColor(HexColor('#'+str(font.color.rgb)))
                page.drawString(x,H-y-h*.5-sz*.32,shape.text)
            page.showPage();page.save()
            sp.run(['pdftoppm','-scale-to',str(max(W,H)),'-singlefile','-png',tmp/'view.pdf',base],check=True)
            if n=='YouTube':continue
            layout="crop=1848:2160:1840:0,scale=770:900:flags=lanczos[clip];[0:v][clip]overlay=830:0" if n=='X' else "scale=1080:608:flags=lanczos[clip];[0:v][clip]overlay=0:742"
            sp.run(['ffmpeg','-loglevel','error','-n','-nostdin','-filter_complex_threads','3','-framerate','24','-loop','1','-i',str(base)+'.png','-threads','3','-i',root/k/f'Maple-{k}-Loop.mp4','-filter_complex','[1:v]'+layout+':shortest=1,format=yuv420p','-an','-threads','5','-c:v','libx264','-crf','16','-preset','veryfast','-movflags','+faststart',str(base)+'.mp4'],check=True)
            print(n,k,flush=True)
