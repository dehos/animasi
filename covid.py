#!/usr/bin/env python3
"""Video 30 detik dari skenario-covid-30-detik.md. Pakai: python3 covid.py"""
import base64, subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright

HTML = r"""<canvas id=c width=720 height=1280></canvas><script>
const g=c.getContext('2d'),W=720,H=1280;
const cl=x=>Math.max(0,Math.min(1,x)),ease=x=>(x=cl(x))*x*(3-2*x);
const dot=(x,y,r,col,a=1)=>{g.globalAlpha=a;g.fillStyle=col;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.globalAlpha=1};
const rect=(x,y,w,h,col,a=1,r=8)=>{g.globalAlpha=a;g.fillStyle=col;g.beginPath();g.roundRect(x,y,w,h,r);g.fill();g.globalAlpha=1};
const line=(p,col,w,a=1)=>{g.globalAlpha=a;g.strokeStyle=col;g.lineWidth=w;g.lineCap='round';g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.stroke();g.globalAlpha=1};
// peta titik: [bujur, lintang, lebar, tinggi]
const land=[[-100,48,35,18],[-95,30,18,12],[-62,-8,18,20],[-66,-35,8,17],[18,8,24,22],[25,-20,15,15],[12,50,24,13],[75,55,65,17],[105,32,25,17],[79,21,11,13],[115,-2,20,6],[134,-25,19,12],[-42,72,14,9]];
const xy=(lon,lat)=>[360+lon*1.9,640-lat*3.4];
const pts=[];for(let lat=-55;lat<=80;lat+=4.5)for(let lon=-170;lon<=175;lon+=6.5)if(land.some(([a,b,w,h])=>((lon-a)/w)**2+((lat-b)/h)**2<1))pts.push(xy(lon,lat));
const wu=xy(114,31),far=Math.max(...pts.map(p=>Math.hypot(p[0]-wu[0],p[1]-wu[1])));
function peta(spread){for(const [x,y] of pts){const hit=Math.hypot(x-wu[0],y-wu[1])<spread*far;dot(x,y,hit?5.5:4,hit?'#ff4d4f':'#4a5272')}}
function s1(t){peta(0);const k=(t%1.2)/1.2;dot(...wu,10+40*k,'#ff4d4f',.45*(1-k));dot(...wu,9,'#ff4d4f')}
function s2(t){const s=ease((t-.3)/3.8);for(const d of [xy(-100,40),xy(12,50),xy(-55,-12),xy(22,0),xy(135,-25),xy(79,21),xy(113,-3)]){
  const u=ease((t-.3)/2.6),m=[(wu[0]+d[0])/2,Math.min(wu[1],d[1])-90];const p=[];for(let i=0;i<=30*u;i++){const v=i/30;p.push([0,1].map(j=>(1-v)**2*wu[j]+2*v*(1-v)*m[j]+v*v*d[j]))}line(p,'#ff4d4f',2,.6)}peta(s)}
function masker(x,y,s,a){line([[x-s,y-s*.3],[x-s*1.6,y-s*.55],[x-s*.9,y+s*.3]],'#cfe8ff',5,a);line([[x+s,y-s*.3],[x+s*1.6,y-s*.55],[x+s*.9,y+s*.3]],'#cfe8ff',5,a);rect(x-s,y-s*.55,s*2,s*1.15,'#9fd0ff',a,22);for(const d of [-.18,.14,.46])line([[x-s*.75,y+s*(d-.1)],[x+s*.75,y+s*(d-.1)]],'#5f93c4',3,a)}
function kota(t,lit,col){[[50,300],[190,420],[330,260],[470,470],[610,340]].forEach(([x,h],i)=>{const top=990-h;rect(x-10,top,90,h,'#232a45');
  for(let r=0;r<Math.floor(h/60);r++)for(let k=0;k<2;k++){const on=lit>((i*7+r*5+k*3)%17)/17;rect(x+4+k*40,top+20+r*56,22,28,on?col:'#161b30',1,3)}});line([[20,992],[700,992]],'#4a5272',4)}
function s3(t){kota(t,ease((t-.8)/4.5),'#ffd166');masker(360,430,95,ease((t-2.6)/1))}
function s4(t){const f=Math.sin(t*5)*3;dot(360,610,120+f*3,'#ffb347',.07);dot(360,610,70+f,'#ffb347',.12);rect(330,660,60,190,'#e9e4d8');line([[360,660],[360,638]],'#777',4);
  g.fillStyle='#ffc55c';g.beginPath();g.moveTo(360+f,560);g.quadraticCurveTo(398,625,360,640);g.quadraticCurveTo(322,625,360+f,560);g.fill()}
function s5(t){const s=ease((t-1)/3.4);for(const [x,y] of pts){const ok=Math.hypot(x-wu[0],y-wu[1])<s*far;dot(x,y,5,ok?'#4cd97b':'#ff4d4f')}
  const a=ease(t/.8),y=270+Math.sin(t*2)*8;rect(322,y-70,76,30,'#aeb6c8',a,6);rect(332,y-42,56,20,'#dfe6f2',a,3);rect(300,y-24,120,150,'#dfe6f2',a,18);rect(312,y+45,96,68,'#4cd97b',a,10);line([[344,y+79],[376,y+79]],'#fff',8,a);line([[360,y+63],[360,y+95]],'#fff',8,a)}
function s6(t){kota(t,1,'#ffe29a');const col=['#4cd97b','#ffd166','#9fd0ff','#ff9f7a'];for(let i=0;i<14;i++){const tx=190+(i%7)*57+(i>6?28:0),ty=i>6?1085:1040,dari=i%2?-60:780,u=ease((t-i*.06)/2);const x=dari+(tx-dari)*u;
  dot(x,ty,15,col[i%4]);rect(x-16,ty+18,32,30,col[i%4],1,14)}dot(360,430,80*ease(t/2),'#ffd166');dot(360,430,130*ease(t/2),'#ffd166',.15)}
const adegan=[[0,5,s1,'Akhir 2019.','Virus baru muncul di Wuhan.'],[5,10,s2,'Maret 2020.','Dunia menyatakan pandemi.'],[10,17,s3,'Jalanan sepi.','Sekolah dan kerja pindah ke rumah.'],
 [17,21,s4,'','Banyak yang tak sempat berpamitan.'],[21,26,s5,'Akhir 2020.','Vaksinasi dimulai. Harapan datang.'],[26,30,s6,'2023. Darurat global berakhir.','Kita belajar saling menjaga.']];
window.draw=T=>{g.globalAlpha=1;g.fillStyle='#0d1020';g.fillRect(0,0,W,H);const [a,b,f,j,s]=adegan.find(x=>T<x[1])||adegan[5];g.save();f(T-a);
 g.textAlign='center';const teks=(str,y,size,col,w)=>{g.font=`${w} ${size}px Inter, sans-serif`;g.fillStyle=col;let baris='',out=[];for(const k of str.split(' ')){if(baris&&g.measureText(baris+' '+k).width>620){out.push(baris);baris=k}else baris=baris?baris+' '+k:k}out.push(baris);out.forEach((l,i)=>g.fillText(l,360,y+i*size*1.25));return out.length};
 g.globalAlpha=ease((T-a)/.5);const n=j?teks(j,130,44,'#fff',700):0;g.globalAlpha=ease((T-a-.6)/.6);teks(s,j?140+n*55:150,36,'#c9cfe3',500);g.restore();
 const gelap=Math.max(1-(T-a)/.35,T>29.6?0:1-(b-T)/.35);if(gelap>0){g.globalAlpha=cl(gelap);g.fillStyle='#0d1020';g.fillRect(0,0,W,H);g.globalAlpha=1}
 return c.toDataURL('image/jpeg',.92).split(',')[1]};
</script>"""

out = Path(__file__).resolve().parent / 'contoh/covid-30-detik.mp4'
out.parent.mkdir(exist_ok=True)
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-i', '-',
                       '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', str(out)], stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.set_content(HTML)
    for i in range(900):
        ff.stdin.write(base64.b64decode(pg.evaluate('t => window.draw(t)', i / 30)))
    b.close()
ff.stdin.close()
if ff.wait():
    raise SystemExit('ffmpeg gagal')
print(out)
