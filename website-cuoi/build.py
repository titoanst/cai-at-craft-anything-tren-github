# Ghép src/ thành một file index.html duy nhất
import base64,os,re,urllib.parse
b=lambda f:base64.b64encode(open('src/'+f,'rb').read()).decode()
VN='U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'
css=''
for fam,w,p in(('Noto Serif Display',300,'ns300'),('Be Vietnam Pro',400,'bv400'),('Be Vietnam Pro',600,'bv600')):
  for s,r in(('vietnamese',VN),('latin','U+0000-00FF,U+2013-2014,U+2018-201D,U+2026')):
    css+=f'@font-face{{font-family:"{fam}";font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b(p+"-"+s+".woff2")}) format("woff2");unicode-range:{r}}}\n'
silk="<svg xmlns='http://www.w3.org/2000/svg' width='72' height='72' fill='none' stroke='#DDB56E' stroke-opacity='.11'>"+''.join(f"<circle cx='{x}' cy='{y}' r='{r}'/>" for x,y in((36,36),(0,0),(72,0),(0,72),(72,72)) for r in(8,16,24))+"</svg>"
p=open('src/page.html').read()
SILK='url("data:image/svg+xml,'+urllib.parse.quote(silk,safe="/:=' ")+'")'
h=p.replace('/*FONTS*/',css).replace('/*SILK*/','url("data:image/svg+xml,'+urllib.parse.quote(silk,safe="/:=' ")+'")').replace('src="PHOTO"','src="data:image/webp;base64,'+b('photo-hd.webp')+'"')
open('index.html','w').write(h);print(len(h))

# Bản nhẹ cho Vercel: ảnh, icon, manifest nằm riêng, phông chữ từ Google Fonts
U='https://ke-hoach-cuoi-titoan-anna.vercel.app/'
v=re.sub(r'<meta name="claude:search"[^\n]*\n','',p).replace('/*FONTS*/\n','').replace('/*SILK*/',SILK).replace('src="PHOTO"','src="photo2.webp"')
v=v.replace('<style>',f'''<meta property="og:title" content="Quốc Toàn & Huỳnh Như · 27.6.2027">
<meta property="og:description" content="Trân trọng kính mời · You are invited">
<meta property="og:image" content="{U}photo2.webp">
<link rel="apple-touch-icon" href="icon2.png">
<link rel="manifest" href="manifest2.webmanifest">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600&family=Noto+Serif+Display:wght@300&display=swap">
<style>''',1)
os.makedirs('vercel',exist_ok=True);open('vercel/index.html','w').write(v);print(len(v.encode()))
