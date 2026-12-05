"""Generates posts3.html (set 4: posts/stories from uploaded inspiration photos)."""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
HEAD=open(os.path.join(HERE,'posts.html')).read().split('<body>')[0]
CSS='''<style>.ins{position:absolute;top:58px;right:64px;font:500 16px Montserrat;letter-spacing:.3em;color:rgba(255,255,255,.85)}
.ins.d{color:var(--gold-ink)}.full{object-position:center}.cap{position:absolute;left:0;right:0;bottom:0;background:var(--card);text-align:center}
.pill{display:inline-block;margin-top:26px;padding:14px 34px;border:1.5px solid var(--gold);border-radius:999px;font:500 22px Montserrat;letter-spacing:.14em;color:var(--gold-ink)}</style>'''
def logo(light=False):
    return f'<div style="position:absolute;top:60px;left:64px;display:flex;align-items:center;gap:12px"><img src="../img/logo.webp" style="width:52px;height:52px;border-radius:50%;object-fit:cover"><b style="font:500 22px \'Bodoni Moda\',serif;letter-spacing:.16em;color:{"#fff" if light else "var(--gold-ink)"}">AMORA</b></div>'
def T(a,b): return f'{a} <span class="it">{b}</span>'
def bleed_card(id,img,eb,t1,t2,txt,pos='center',h=1000):
    return f'''<section class="p" id="{id}"><img class="full" src="inspo/{img}" style="height:{h}px;object-position:{pos}">{logo(True)}
<div class="cap" style="height:{1350-h+40}px;border-radius:40px 40px 0 0;padding-top:46px"><div class="eyebrow">{eb}</div>
<h2 class="serif" style="font-size:66px;line-height:1.05;margin:16px 60px 0">{T(t1,t2)}</h2><p style="font-size:25px;color:var(--soft);margin:14px 90px 0;line-height:1.45">{txt}</p></div></section>'''
def arch(id,img,eb,t1,t2,txt,bg='var(--blush)',pos='center',dark=False):
    ink='#f6e9e6' if dark else 'var(--ink)'; sub='#cdb8b4' if dark else 'var(--soft)'
    return f'''<section class="p" id="{id}" style="background:{bg};color:{ink}">{logo(dark)}
<div class="center" style="position:absolute;top:150px;left:70px;right:70px"><div class="eyebrow">{eb}</div><h2 class="serif" style="font-size:76px;line-height:1.04;margin-top:18px">{T(t1,t2)}</h2></div>
<div class="arch" style="left:170px;top:400px;width:740px;height:740px;border-radius:370px 370px 8px 8px"><img src="inspo/{img}" style="object-position:{pos}"></div>
<p class="center" style="position:absolute;left:90px;right:90px;bottom:70px;font-size:26px;color:{sub};margin:0;line-height:1.45">{txt}</p></section>'''
def two(id,a,b,eb,t1,t2,txt):
    return f'''<section class="p" id="{id}" style="background:var(--card)">{logo()}
<div class="center" style="position:absolute;top:150px;left:70px;right:70px"><div class="eyebrow">{eb}</div><h2 class="serif" style="font-size:76px;line-height:1.04;margin-top:18px">{T(t1,t2)}</h2></div>
<div class="arch" style="left:80px;top:420px;width:445px;height:720px;border-radius:223px 223px 8px 8px"><img src="inspo/{a}"></div>
<div class="arch" style="left:555px;top:420px;width:445px;height:720px;border-radius:223px 223px 8px 8px"><img src="inspo/{b}"></div>
<p class="center" style="position:absolute;left:90px;right:90px;bottom:70px;font-size:26px;color:var(--soft);margin:0">{txt}</p></section>'''
def slide(id,img,t1,t2,n):
    return f'''<section class="p" id="{id}"><img class="full" src="inspo/{img}" style="height:1140px">
<div class="cap" style="height:250px;padding-top:40px"><h3 class="serif" style="font-size:54px">{T(t1,t2)}</h3><div class="eyebrow" style="font-size:18px;margin-top:14px">{n}</div></div></section>'''
def story(id,img,eb,t1,t2,txt,cta,pos='center'):
    return f'''<section class="p story" id="{id}"><img class="full" src="inspo/{img}" style="object-position:{pos}">
<div class="shade" style="background:linear-gradient(180deg,rgba(43,31,34,.85) 0%,rgba(43,31,34,.55) 22%,rgba(43,31,34,0) 40%,rgba(43,31,34,0) 58%,rgba(43,31,34,.82) 100%)"></div><div class="frame"></div>
<div class="center" style="position:absolute;top:240px;left:80px;right:80px;color:#fff"><div class="eyebrow" style="color:#f3e3c3">{eb}</div><h2 class="serif" style="font-size:100px;line-height:1.02;margin-top:20px;text-shadow:0 2px 18px rgba(0,0,0,.3)">{T(t1,t2)}</h2></div>
<div class="center" style="position:absolute;left:80px;right:80px;bottom:250px;color:#fff"><p style="font-size:32px;line-height:1.45;margin:0 0 30px">{txt}</p><span class="btn">{cta}</span></div></section>'''
def story_arch(id,img,eb,t1,t2,txt,cta):
    return f'''<section class="p story" id="{id}" style="background:var(--blush)">
<div class="center" style="position:absolute;top:240px;left:80px;right:80px"><div class="eyebrow">{eb}</div><h2 class="serif" style="font-size:100px;line-height:1.02;margin-top:20px">{T(t1,t2)}</h2></div>
<div class="arch" style="left:190px;top:600px;width:700px;height:860px;border-radius:350px 350px 8px 8px"><img src="inspo/{img}"></div>
<div class="center" style="position:absolute;left:80px;right:80px;bottom:240px"><p style="font-size:32px;color:var(--soft);margin:0 0 28px">{txt}</p><span class="btn">{cta}</span></div></section>'''
S=[
 bleed_card('post-23-first-birthday','i01.jpg','First birthday','Sage, cream','& teddy bears','Soft balloons, daisies and a little bear for the very first candle.',h=1010),
 bleed_card('post-24-garden-table','i02.jpg','Garden dinner','Blush tables','under the trees','Pink linen, wild roses and candlelight for a long summer evening.',pos='center 60%'),
 arch('post-25-modern-ceremony','i03.jpg','Ceremony','Soft, modern','& romantic','Draped walls, floating florals and an aisle in white.',bg='var(--card)'),
 arch('post-26-baptism','i08.jpg','Baptism','Our little','angel','Ivory, gold and candlelight for a blessed day.',pos='50% 50%'),
 bleed_card('post-27-oh-baby','i09.jpg','Baby shower','Oh baby,','in blue','Cloud balloons, blue roses and a table by the pool.',h=1010),
 bleed_card('post-28-red-dinner','i12.jpg','Private dinner','Red roses','& candlelight','A dinner for two, or for twenty. Perfect for your anniversary or Valentine’s Day.',pos='center 70%'),
 arch('post-29-marry-me-garden','i13.jpg','Proposals','Will you','marry me?','Twinkle lights, white roses and a path of candles.',bg='var(--night)',dark=True),
 slide('post-30-birthday-1','i11.jpg','Birthday','ideas','01 / 04 · SWIPE →').replace('</h3>','</h3>',1),
 slide('post-30-birthday-2','i20.jpg','Bows','& blush','02 / 04'),
 slide('post-30-birthday-3','i07.jpg','A garden','story','03 / 04'),
 slide('post-30-birthday-4','i18.jpg','Pastel','dreams','04 / 04'),
 two('post-31-pink-or-blue','i16.jpg','i17.jpg','Baby shower','Pink','or blue?','Teddy bears, balloons and soft florals. Which one is yours?'),
 bleed_card('post-32-white-aisle','i06.jpg','Weddings','An aisle','in white','A thousand white roses, a lake view and a walk to remember.',h=1010),
 story('story-09-dream-blue','i04.jpg','Celebrations','Dream','in blue','Balloon clouds and crystal light','DM us your date'),
 story('story-10-candles','i10.jpg','Proposals','Your moment,','by candlelight','Rose petals and a hundred candles','DM us “YES”','center 70%'),
 story('story-11-beach','i14.jpg','Proposals','Sunset','on the beach','A floral heart by the ocean','DM us “YES”'),
 story('story-12-evening-glow','i05.jpg','Private dinners','An evening','that glows','Clear balloons, white roses, candlelight','Plan your dinner'),
 story_arch('story-13-pastel','i19.jpg','Birthdays','Pink,','pastel & sweet','Cakes, florals and balloon arches','Plan your party'),
 story('story-14-red','i12.jpg','Private dinners','Red roses','& candlelight','Your anniversary, beautifully set','Book a dinner'),
 story('story-15-garden','i02.jpg','Garden dinners','Long tables','under trees','Blush linen and wild roses','DM us'),
 story_arch('story-16-first-birthday','i01.jpg','First birthday','One','little year','Sage, cream and teddy bears','Plan your party'),
]
out=HEAD.replace('</head>',CSS+'</head>')+'<body>\n'+'\n'.join(S)+'\n</body></html>'
open(os.path.join(HERE,'posts3.html'),'w').write(out)
