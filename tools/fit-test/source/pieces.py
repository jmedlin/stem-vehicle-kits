#!/usr/bin/env python3
# Writes the fit test's Partdown files. Edit the sizes here, then run make.mjs. Lengths are in mm
import math,os,sys
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'model')
os.makedirs(OUT,exist_ok=True)
GRIP=[2.7,2.8,2.9,3.0,3.1]; PILOT=[2.4,2.5,2.6,2.7,2.8]; TUBE=[4.1,4.2,4.3,4.4,4.5]; BARREL=[13.3,13.7,14.1]
CAP=[2.8,2.9,3.0,3.1,3.2]; STRETCH=[0,.3,.75]; SOFT_ROD=[2.6,2.8,3.0]; SOFT_PILOT=[2.4,2.6,2.8]; FLATS=[3.4,3.6,3.8]
SLOT=[2.9,3.0,3.1,3.2,3.3,3.4]; PIN=[7.8,8.0,8.2]; CLEAR=[3.2,3.4,3.6]; TOOTH=[2.20,2.35]
PLA='  material "PLA"\n  color "#f3ecdc"\n  made by print(walls: 3, infill: 20, supports: false)'
TPU='  material "TPU 95A" (density: 1210 kg/m3)\n  color "#454a52"\n  made by print(walls: 2, infill: 15, supports: false)'
PLY='  material "Birch plywood" (density: 680 kg/m3)\n  color "#dfc194"\n  made by laser then engrave'
SEAT='  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n  frame print_bed = place(origin: [0, 0, 0], z: [0, 0, -1], x: [1, 0, 0])'
FLAT='  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])'
f=lambda v:f'{v:.4f}'.rstrip('0').rstrip('.')
P=lambda x,y:f'[{f(x)} mm, {f(y)} mm]'
circ=lambda d,x,y:f'circle(d: {f(d)} mm, center: {P(x,y)})'
rect=lambda w,h,x,y,c=0:f'rect({f(w)} mm, {f(h)} mm, center: {P(x,y)}'+(f', corner: {f(c)} mm' if c else '')+')'
text=lambda s,h,x,y:f'text("{s}", height: {f(h)} mm, font: bold, at: {P(x,y)}, align: center)'
def words(name,z,items,depth=.6):
    b='\n'.join(f'    w{i} = {text(*t)}' for i,t in enumerate(items))
    return f'  sketch {name}_plan on xy({f(z)} mm) {{\n{b}\n    all = '+' + '.join(f'w{i}' for i in range(len(items)))+f' }}\n  {name} = cut({name}_plan, depth: {f(depth)} mm)'
def part(file,title,head,body,flat=False): open(f'{OUT}/{file}.part.txt','w').write(f'partdown 3\npart "{title}" {{\n{head}\n{body}\n{FLAT if flat else SEAT}\n}}\n')
def ext(name,shape,h,z=0): return f'  sketch {name}_plan on xy({f(z)} mm) {{ {shape} }}\n  {name} = extrude({name}_plan, {f(h)} mm)'
row=lambda n,p:[(i-(n-1)/2)*p for i in range(n)]

# 1 Rod grip: the kit wheels' hub, five times, with the ribs moved in or out
X=row(5,14); b=[ext('strip',f'strip = {rect(70,14,0,9,2)}',2),ext('hubs',' '.join(['hubs =',' + '.join(circ(10.16,x,0) for x in X)]),13.4)]
b.append(f'  // Open end on the bed and closed at the top, as the wheels print\n  sketch bore_plan on xy(12.33 mm) {{ bores = '+' + '.join(circ(3.302,x,0) for x in X)+' }\n  bores = cut(bore_plan, depth: 12.33 mm)')
r=[]
for x,g in zip(X,GRIP):
    for k in range(3): a=k*2*math.pi/3; q=g/2+.508; r.append(circ(1.016,x+q*math.cos(a),q*math.sin(a)))
b.append('  // Three crush ribs in each. The number is the gap between them\n'+ext('ribs','ribs = '+' + '.join(r),10.16,1.016))
b.append(words('marks',2,[(f'{g:.1f}',4.5,x,6.2) for x,g in zip(X,GRIP)]+[('ROD IN WHEEL',3.2,0,12)])); part('t_hubs','Rod grip hubs',PLA,'\n'.join(b))

# 2 Screw pilots, from the top and from the side
X=row(5,12); b=[ext('block',f'block = {rect(60,18,0,0,1)}',12)]
b.append('  sketch top_plan on xy(12 mm) { tops = '+' + '.join(circ(d,x,5) for x,d in zip(X,PILOT))+' }\n  tops = cut(top_plan, depth: 10 mm)')
b.append('  sketch side_plan on xz(9 mm) { sides = '+' + '.join(circ(d,x,6) for x,d in zip(X,PILOT))+' }\n  sides = cut(side_plan, depth: 9.5 mm)')
b.append(words('marks',12,[(f'{d:.1f}',3.8,x,-2.4) for x,d in zip(X,PILOT)]+[('M3 SCREW',3,0,-7.2)])); part('t_screws','Screw pilot block',PLA,'\n'.join(b))

# 3 Tube holes on their side, as in the axle blocks, and a round peg like the pivot pins
b=[ext('block',f'block = {rect(60,10.16,0,0,1)}',9),ext('strip',f'strip = {rect(14,10.16,36,0,1)}',2),ext('peg',f'peg = {circ(7.62,37,0)}',8)]
b.append('  sketch side_plan on xz(5.08 mm) { sides = '+' + '.join(circ(d,x,4.5) for x,d in zip(X,TUBE))+' }\n  sides = cut(side_plan)')
b.append(words('marks',9,[(f'{d:.1f}',4,x,-.4) for x,d in zip(X,TUBE)]+[('TUBE',2.8,0,-4.4)])); b.append(words('peg_mark',8,[('7.6',3,37,-1.5)],.5)); part('t_tube','Tube block and peg',PLA,'\n'.join(b))

# 4 Syringe clamps. Each springs open by its own slit, on thin links
X=row(3,20); b=[ext('links',f'links = {rect(50,4,0,0)}',1)]
b.append('  sketch side_plan on xz(-4.05 mm) {\n    blocks = '+' + '.join(rect(17.78,16.76,x,8.38,1) for x in X)+'\n    pockets = '+' + '.join(circ(d,x,8.38) for x,d in zip(X,BARREL))+'\n    slits = '+' + '.join(rect(1.78,8,x,14) for x in X)+'\n    outline = blocks - pockets - slits }\n  clamps = extrude(side_plan, 8.1 mm)')
b.append(words('marks',16.76,[t for x,d in zip(X,BARREL) for t in (('%d'%d,3.8,x-4.7,-1.9),(f'{d:.1f}'[-2:],3.8,x+4.6,-1.9))])); part('t_clamps','Syringe clamps',PLA,'\n'.join(b))

# 5 Stretch bars and the soft loop. The loop has the tank tread's wall and width
C,WD=40,15; per=2*C+math.pi*WD
for i,e in enumerate(STRETCH):
    c=C+e/100*per/2; part(f't_bar_{i+1}',f'Stretch bar {e}%',PLA,ext('bar',f'bar = slot(from: {P(-c/2,0)}, to: {P(c/2,0)}, width: {WD} mm)',3)+'\n'+words('marks',3,[(f'{e}%',6,0,-3)]))
part('t_loop','Stretch loop',TPU,ext('loop',f'outside = slot(from: {P(-C/2,0)}, to: {P(C/2,0)}, width: {f(WD+3.048)} mm)\n    inside = slot(from: {P(-C/2,0)}, to: {P(C/2,0)}, width: {WD} mm)\n    ring = outside - inside',12.7))

# 6 Snap caps: the kit cap, turned a quarter, with the pocket's thickness changed
S=[(-5.08,-1.27),(5.08,-1.27),(5.08,0),(4.191,1.016),(5.08,3.302),(4.318,5.08),(-4.318,5.08),(-5.08,3.302),(-4.191,1.016),(-5.08,0)]
for i,t in enumerate(CAP):
    part(f't_cap_{i+1}',f'Snap cap {t}',TPU,ext('cap',f'cap = {rect(14.732,8.128,0,0,2.54)}',6.858)+f'\n  soft = fillet(edges(cap.top, cap.sides), 0.8 mm)\n  sketch pocket_plan on xz({f(t/2)} mm) {{ pocket = polygon([{", ".join(P(*q) for q in S)}]) }}\n  pocket = cut(pocket_plan, depth: {f(t)} mm)\n'+words('marks',6.858,[(f'{t:.1f}',4,0,-2)],.5))

# 7 Soft holes: rod end cap, screw pilot and motor shaft
X=row(9,12); b=[ext('strip',f'strip = {rect(107,14,0,9,2)}',2),ext('posts','posts = '+' + '.join(circ(10.4,x,0) for x in X),8)]
b.append('  sketch bore_plan on xy { bores = '+' + '.join(circ(d,x,0) for x,d in zip(X,SOFT_ROD+SOFT_PILOT))+'\n'+'\n'.join(f'    m{i} = {circ(5.3,x,0)} & {rect(w,8,x,0)}' for i,(x,w) in enumerate(zip(X[6:],FLATS)))+'\n    all = bores + m0 + m1 + m2 }\n  bores = cut(bore_plan)')
b.append(words('marks',2,[(f'{v:.1f}',4,x,6.4) for x,v in zip(X,SOFT_ROD+SOFT_PILOT+FLATS)]+[('ROD END',3.2,X[1],12),('M3 SCREW',3.2,X[4],12),('MOTOR',3.2,X[7],12)])); part('t_soft','Soft hole strip',TPU,'\n'.join(b))

# 8 Plywood
T=lambda x,y:'polygon(['+', '.join(P(x+a,y+c) for a,c in [(-5.08,-2),(5.08,-2),(5.08,3.175),(4.191,4.191),(5.08,6.477),(4.318,8.255),(-4.318,8.255),(-5.08,6.477),(-4.191,4.191),(-5.08,3.175)])+'])'
W,H=158.08,92; cx=[41.02,117.06]; cy=7.62; add=[T(40,H),T(118,H)]; cut=[circ(66.04,x,cy) for x in cx]; teeth=[]; w=[]
for x,t in zip(cx,TOOTH):
    for a in (90,-6,186):
        u=(math.cos(math.radians(a)),math.sin(math.radians(a))); r0,r1=1.42*25.4,(t/2+.1)*25.4
        teeth.append(f'slot(from: {P(x+u[0]*r0,cy+u[1]*r0)}, to: {P(x+u[0]*r1,cy+u[1]*r1)}, width: 5.08 mm)')
    w.append((f'NOODLE {t:.2f} IN',3.2,x,45.2))
for i,s in enumerate(SLOT): x=10+13*i; cut.append(rect(s,10.16,x,57.5)); w.append((f'{s:.1f}',3.2,x,64.2))
w.append(('PLYWOOD SLOT',2.8,42.5,69))
for i,s in enumerate(PIN): x=90+13*i; cut.append(circ(s,x,57.5)); w.append((f'{s:.1f}',3.2,x,64.2))
w.append(('PEG',2.8,103,69))
for i,s in enumerate(TUBE): x=10+13*i; cut.append(circ(s,x,77)); w.append((f'{s:.1f}',3.2,x,80.8))
w.append(('TUBE',2.8,36,85.8))
for i,s in enumerate(CLEAR): x=90+13*i; cut.append(circ(s,x,77)); w.append((f'{s:.1f}',3.2,x,80.8))
w.append(('SCREW',2.8,103,85.8)); cut.append(rect(20,20,143,62.5)); w.append(('20.0 SQUARE',2.6,143,75))
b=f'  sketch plan on xy {{\n    body = {rect(W,H,W/2,H/2,2)}\n    tabs = {" + ".join(add)}\n    holes = {" + ".join(cut)}\n    teeth = {" + ".join(teeth)}\n    outline = body + tabs - holes + teeth }}\n  panel = extrude(plan, 0.125 inch)\n'+words('marks',3.175,w,.7)
part('t_plate','Plywood test plate',PLY,b,True)
b=f'  sketch plan on xy {{\n    body = {rect(30,18,0,0,2)}\n    tongue = {rect(10.16,12,0,-13)}\n    hole = {rect(10.16,3.175,0,-1)}\n    outline = body + tongue - hole }}\n  panel = extrude(plan, 0.125 inch)\n'+words('marks',3.175,[('PANEL',3.2,0,3)],.7)
part('t_panel','Plywood test panel',PLY,b,True)

parts=[('hubs','t_hubs',0,0),('screws','t_screws',80,0),('tube','t_tube',80,30),('clamps','t_clamps',0,35)]+[(f'bar_{i+1}',f't_bar_{i+1}',0,60+20*i) for i in range(3)]+[('loop','t_loop',80,60)]+[(f'cap_{i+1}',f't_cap_{i+1}',55+18*i,80) for i in range(5)]+[('soft','t_soft',90,100),('plate','t_plate',-30,-120),('panel','t_panel',155,-60)]
a='partdown 3\nassembly "Kit fit test" {\n  // Not a kit. Each piece has the kits\' own shapes, with one size changed at a time\n'+''.join(f'  use {n} = part("{p}.part")\n' for n,p,_,_ in parts)+'\n  frame table = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n'
a+=''.join(f'  frame {n}_spot = place(origin: [{x} mm, {y} mm, 0], z: [0, 0, 1], x: [1, 0, 0])\n' for n,_,x,y in parts)+''.join(f'  joint {n}_fix = fixed({n}_spot, {n}.seat, same_way: true)\n' for n,*_ in parts)+'}\n'
open(OUT+'/fit_test.asm.txt','w').write(a); print(len(parts),'parts')
