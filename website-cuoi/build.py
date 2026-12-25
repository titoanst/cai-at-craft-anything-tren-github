# Ghép src/ thành một file index.html duy nhất
import base64,os,re,urllib.parse
b=lambda f:base64.b64encode(open('src/'+f,'rb').read()).decode()
VN='U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'
css=''
for fam,w,p in(('Noto Serif Display',300,'ns300'),('Be Vietnam Pro',400,'bv400'),('Be Vietnam Pro',600,'bv600')):
  for s,r in(('vietnamese',VN),('latin','U+0000-00FF,U+2013-2014,U+2018-201D,U+2026')):
    css+=f'@font-face{{font-family:"{fam}";font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b(p+"-"+s+".woff2")}) format("woff2");unicode-range:{r}}}\n'
GR='url("data:image/svg+xml,'+urllib.parse.quote("<svg xmlns='http://www.w3.org/2000/svg' width='260' height='260'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.75' numOctaves='3' seed='4'/><feColorMatrix values='0 0 0 0 .35 0 0 0 0 .28 0 0 0 0 .22 0 0 0 .22 -.03'/></filter><rect width='260' height='260' filter='url(#n)'/></svg>",safe="/:=' ")+'")'
p=open('src/page.html').read().replace('/*GRAIN*/',GR)
h=p.replace('/*FONTS*/',css).replace('src="PHOTO"','src="data:image/webp;base64,'+b('photo-hd.webp')+'"')

for k in('a2','a3'):h=h.replace(f'src="{k.upper()}"','src="data:image/webp;base64,'+b(k+'.webp')+'"')
open('index.html','w').write(h);print(len(h))

# Bản nhẹ cho Vercel: ảnh, icon, manifest nằm riêng, phông chữ từ Google Fonts
U='https://ke-hoach-cuoi-titoan-anna.vercel.app/'
v=re.sub(r'<meta name="claude:search"[^\n]*\n','',p).replace('/*FONTS*/\n','').replace('src="PHOTO"','src="photo2.webp"')
for k in('a2','a3'):v=v.replace(f'src="{k.upper()}"',f'src="{k}.webp"')
v=v.replace('<style>',f'''<meta property="og:title" content="Quốc Toàn & Huỳnh Như · 27.6.2027">
<meta property="og:description" content="Trân trọng kính mời · You are invited">
<meta property="og:image" content="{U}og.jpg">
<link rel="apple-touch-icon" href="icon2.png">
<link rel="manifest" href="manifest2.webmanifest">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600&family=Noto+Serif+Display:wght@300&display=swap">
<style>''',1)
os.makedirs('vercel',exist_ok=True);open('vercel/index.html','w').write(v);print(len(v.encode()))
