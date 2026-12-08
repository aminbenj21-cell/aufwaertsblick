import pymupdf, os
W='/tmp/claude-0/s/128741010367/scratchpad/wb/'
SRC='/tmp/claude-0/s/128741010367/scratchpad/pdfs/'
OUT=W+'out/'; os.makedirs(OUT,exist_ok=True)
LOGO='/home/user/aufwaertsblick/img/logo-160.png'
ARCH=pymupdf.Archive(W)
FONTCSS='''
@font-face{font-family:I;src:url(inter-latin-400-normal.ttf)}
@font-face{font-family:I;font-weight:bold;src:url(inter-latin-600-normal.ttf)}
@font-face{font-family:T;font-weight:bold;src:url(inter-tight-latin-700-normal.ttf)}
* {font-family:I;color:#18181a}
p{margin:0 0 7px 0}
b{font-weight:bold}
'''
def hx(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))
INK=hx('#18181a'); MUT=hx('#6e6e73'); LINE=hx('#e3e2de'); STRIP=hx('#f4f1ef')

def html(page,rect,body,size=10.5,lh=1.55,extra=''):
    css=FONTCSS+f'* {{font-size:{size}pt;line-height:{lh}}}'+extra
    sp,scale=page.insert_htmlbox(rect,body,css=css,archive=ARCH,scale_low=0.8)
    if sp<0: raise SystemExit(f'Text passt nicht: {body[:60]}')
    return sp,scale

def box(page,rect,body,acc,tint,size=9.8,white_under=True):
    r=pymupdf.Rect(rect)
    if white_under: page.draw_rect(r+(-1,-4,1,4),color=None,fill=(1,1,1))
    page.draw_rect(r,color=None,fill=hx(tint))
    page.draw_rect(pymupdf.Rect(r.x0,r.y0,r.x0+2.2,r.y1),color=None,fill=hx(acc))
    html(page,pymupdf.Rect(r.x0+14,r.y0+9,r.x1-12,r.y1-6),body,size=size,lh=1.5)

def redact_lines(page,rect):
    page.add_redact_annot(pymupdf.Rect(rect),fill=False)
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,text=pymupdf.PDF_REDACT_TEXT_REMOVE)

def redact_chars(page,predicate):
    """entfernt einzelne Zeichen (rawdict), für die predicate(line_text, idx, char) True ist"""
    n=0
    for b in page.get_text('rawdict')['blocks']:
        for l in b.get('lines',[]):
            chars=[c for s in l['spans'] for c in s['chars']]
            txt=''.join(c['c'] for c in chars)
            for i,c in enumerate(chars):
                if predicate(txt,i,c['c']):
                    bb=pymupdf.Rect(c['bbox']); h=bb.height; bb.x0+=0.3; bb.x1-=0.3; bb.y0+=h*0.35; bb.y1-=h*0.25
                    page.add_redact_annot(bb,fill=False); n+=1
    if n: page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    return n

def new_page(doc,at,acc,eyebrow,title,footer,num):
    p=doc.new_page(pno=at,width=594.96,height=841.92)
    p.draw_rect(pymupdf.Rect(0,0,17.2,841.92),color=None,fill=STRIP)
    html(p,pymupdf.Rect(56.7,52,540,68),f'<span style="color:{acc};font-weight:bold;letter-spacing:2.2pt">{eyebrow.upper()}</span>',size=7.8,lh=1.2)
    p.draw_rect(pymupdf.Rect(57,75,84.8,76.5),color=None,fill=hx(acc))
    html(p,pymupdf.Rect(56.7,88,540,122),f'<span style="font-family:T;font-weight:bold">{title}</span>',size=21,lh=1.2)
    p.draw_rect(pymupdf.Rect(57,796.5,538.5,797.2),color=None,fill=LINE)
    p.insert_image(pymupdf.Rect(57,802.5,72.8,819),filename=LOGO)
    html(p,pymupdf.Rect(78,805,400,818),f'<span style="color:#6e6e73">{footer}</span>',size=7.5,lh=1.2)
    html(p,pymupdf.Rect(480,803.5,538.6,816),f'<div style="text-align:right;color:#6e6e73">{num}</div>',size=7.5,lh=1.2)
    return p

def table(rows,acc,head=None,widths=None):
    h=''
    if head: h='<tr>'+''.join(f'<td style="font-weight:bold;color:{acc};font-size:7.6pt;letter-spacing:1pt;padding:0 6px 4px 0">{x.upper()}</td>' for x in head)+'</tr>'
    b=''
    for r in rows:
        b+='<tr>'+''.join(f'<td style="vertical-align:top;padding:6px 8px 6px 0;border-top:0.6pt solid #e3e2de{";width:"+widths[i] if widths else ""}">{x}</td>' for i,x in enumerate(r))+'</tr>'
    return f'<table style="width:100%;border-collapse:collapse">{h}{b}</table>'

def flow(page,y,body,x0=56.7,x1=538,size=10.2,lh=1.5,maxy=788):
    """setzt Text ab y, gibt neues y zurück"""
    r=pymupdf.Rect(x0,y,x1,maxy)
    sp,sc=html(page,r,body,size=size,lh=lh)
    return y+(r.height-sp)

def rows(page,y,data,acc,head=None,split=150,size=9.8,gap=7,maxy=788):
    if head:
        html(page,pymupdf.Rect(56.7,y,split-8,y+12),f'<span style="color:{acc};font-weight:bold;letter-spacing:1pt">{head[0].upper()}</span>',size=7.4,lh=1.2)
        html(page,pymupdf.Rect(split,y,538,y+12),f'<span style="color:{acc};font-weight:bold;letter-spacing:1pt">{head[1].upper()}</span>',size=7.4,lh=1.2)
        y+=15
    for a,b in data:
        page.draw_rect(pymupdf.Rect(56.7,y,538,y+0.6),color=None,fill=LINE)
        y+=gap
        ya=flow(page,y,a,56.7,split-8,size=size,maxy=maxy)
        yb=flow(page,y,b,split,538,size=size,maxy=maxy)
        y=max(ya,yb)+gap-4
    return y
