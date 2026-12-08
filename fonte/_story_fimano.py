import random
from PIL import Image, ImageDraw, ImageFont
G='/usr/share/fonts/truetype/google-fonts/'
def P(w,s): return ImageFont.truetype(G+'Poppins-%s.ttf'%w,s)
def LI(s):
    f=ImageFont.truetype(G+'Lora-Italic-Variable.ttf',s)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
RED=(168,20,30);RED2=(110,10,20);GOLD=(240,200,110);CREAM=(255,248,236);INK=(60,20,16);GREEN=(14,70,46)
W,H=1080,1920
im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
for y in range(H):
    k=y/H;d.line([(0,y),(W,y)],fill=tuple(int(RED[i]*(1-k)+RED2[i]*k) for i in range(3)))
r=random.Random(5);ov=Image.new('RGBA',(W,H),(0,0,0,0));od=ImageDraw.Draw(ov)
for _ in range(120):
    x,y,rad=r.randint(0,W),r.randint(0,H),r.choice([2,3,4,5])
    od.ellipse([x-rad,y-rad,x+rad,y+rad],fill=(255,240,200,r.randint(60,150)))
im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB');d=ImageDraw.Draw(im)
def ctr(t,f,y,fill,cx=W/2):
    d.text((cx-d.textlength(t,font=f)/2,y),t,font=f,fill=fill)
def fit(t,fn,s,mw):
    while d.textlength(t,font=fn(s))>mw: s-=1
    return fn(s)
# selo da logo
cx,cy,R=W//2,300,215
d.ellipse([cx-R-12,cy-R-12,cx+R+12,cy+R+12],fill=GOLD)
d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=CREAM)
lg=Image.open('/home/claude/buffetize/img/logo.png').convert('RGBA');lg.thumbnail((360,360))
im.paste(lg,(cx-lg.width//2,cy-lg.height//2),lg)
ctr('Boas Festas',LI(78),560,GOLD)
ctr('Encomendas de',P('Bold',54),680,CREAM)
ctr('Natal e Réveillon',fit('Natal e Réveillon',LI,128,W-120),740,CREAM)
d.line([(240,920),(W-240,920)],fill=GOLD,width=4)
# cartão creme central
d.rounded_rectangle([60,960,W-60,1560],radius=40,fill=CREAM,outline=GOLD,width=6)
ctr('PEÇA ATÉ',P('Bold',40),990,RED)
for cxx,a,b in [(300,'NATAL','15/12'),(780,'RÉVEILLON','26/12')]:
    ctr(a,P('Bold',44),1060,GREEN,cxx)
    ctr(b,fit(b,lambda s:P('Bold',s),130,380),1115,RED,cxx)
d.line([(W//2,1070),(W//2,1250)],fill=GOLD,width=4)
d.line([(140,1300),(W-140,1300)],fill=GOLD,width=3)
ctr('VEJA O CARDÁPIO NO SITE',P('Bold',40),1330,GREEN)
ctr('buffetize.com.br',fit('buffetize.com.br',lambda s:P('Bold',s),100,W-200),1395,RED)
# whatsapp
d.rounded_rectangle([60,1600,W-60,1840],radius=40,fill=GREEN,outline=GOLD,width=6)
ctr('ENCOMENDE PELO WHATSAPP',fit('ENCOMENDE PELO WHATSAPP',lambda s:P('Bold',s),44,W-200),1635,CREAM)
ctr('(16) 3202-3260',fit('(16) 3202-3260',lambda s:P('Bold',s),120,W-240),1705,GOLD)
im.save('fimano/story_fimano_B.jpg',quality=93)
