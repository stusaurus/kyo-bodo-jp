from pathlib import Path
import math,random
rng=random.Random(8841)
S=['''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="520" viewBox="0 0 1000 520">
<title>夜の河畔に花火が開く前の水面</title><desc>夜に染まる川向こうの家並みと、3つの抽象的な花火。きょうボドのオリジナル挿絵。</desc>
<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#101c34"/><stop offset=".74" stop-color="#241e36"/><stop offset="1" stop-color="#664048"/></linearGradient><linearGradient id="river" x2="0" y2="1"><stop stop-color="#42516b"/><stop offset="1" stop-color="#121c32"/></linearGradient><radialGradient id="haze"><stop stop-color="#c8a49c" stop-opacity=".35"/><stop offset="1" stop-color="#152538" stop-opacity="0"/></radialGradient></defs>
<path d="M0 0h1000v520H0z" fill="url(#sky)"/><ellipse cx="493" cy="322" rx="440" ry="180" fill="url(#haze)"/>
<path d="M0 373Q117 324 239 359T468 360Q631 345 701 354Q838 317 1000 360V441H0Z" fill="#2c2d42"/>
<path d="M0 396Q140 398 246 405Q402 407 528 399T770 403T1000 390V520H0Z" fill="url(#river)"/>
<path d="M0 407q160-8 330 5t370 0t300 3" fill="none" stroke="#c39b8e" opacity=".38"/>
''']
for cx,cy,R,N,cs in [(240,174,100,29,('#edbc81','#ed817c')),(530,133,121,37,('#f5d8a1','#d5be9a')),(790,206,98,31,('#83d0cd','#8caec8'))]:
 S.append(f'<circle cx="{cx}" cy="{cy}" r="{R*.93}" fill="url(#haze)" opacity=".29"/>')
 for j in range(N):
  a=j*math.tau/N+rng.uniform(-.04,.04);r=R*rng.uniform(.69,1.12);x,y=math.cos(a),math.sin(a)
  def at(k):return f'{cx+x*r*k:.1f} {cy+y*r*k+(11*k*k):.1f}'
  w=rng.uniform(.65,1.75)
  col=cs[j%2]
  S.append(f'<path d="M{at(.23)} Q{at(.66)} {at(1)}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round" opacity="{rng.uniform(.43,.90):.2f}" stroke-dasharray="{rng.uniform(4,15):.1f} {rng.uniform(3,8):.1f}"/>')
  if j%2==0:
   p=at(1.15).split();S.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="{rng.uniform(.5,2.2):.1f}" fill="{col}" opacity=".66"/>')
 S.append(f'<circle cx="{cx}" cy="{cy}" r="3" fill="{cs[0]}" opacity=".92"/>')
 for j in range(14):
  y=rng.randint(422,510);x=cx+rng.randint(-99,99);l=rng.randint(9,50)
  S.append(f'<path d="M{x} {y}h{l}" stroke="{cs[j%2]}" stroke-width="{rng.choice([1,2])}" opacity="{rng.uniform(.13,.42):.2f}"/>')
for i,x in enumerate(range(5,1000,25)):
 h=rng.randint(11,35);lo=395+rng.randint(-6,3);w=rng.randint(13,25)
 S.append(f'<path d="M{x} {lo-h}l{w/2:g} -6 {w/2:g} 6v{h}h-{w}Z" fill="#171d2d"/><path d="M{x+5} {lo-8}h{w//3}" opacity=".62" stroke="#ebbc83" stroke-width="1.5"/>')
for i in range(43):
 x=rng.randrange(12,982);y=rng.randrange(19,338);S.append(f'<circle cx="{x}" cy="{y}" r="{rng.uniform(.35,1.3):.2f}" fill="#f3dbbf" opacity="{rng.uniform(.16,.57):.2f}"/>')
S.append('<path d="M0 487q160-8 270 25l-5 8H0zM1000 473q-90 13-178 47h178z" fill="#121927"/><path d="M885 520q17-42 47-81m-26 67q13-19 43-30m-28 30q34-43 78-65M61 520q-18-24-61-39" fill="none" stroke="#26354a" stroke-width="3.2"/></svg>')
if __name__ == '__main__':
 Path(__file__).resolve().parents[2].joinpath('assets/rules/hanabi-midnight-river.svg').write_text(''.join(S)+'\n')
