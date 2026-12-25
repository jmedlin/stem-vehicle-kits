# python3 gen.py OUTDIR: writes the kits' part and assembly files. Use . to refresh this folder. The fit sizes are in sizes.py
import os,shutil,math,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sizes as FIT
OUT=sys.argv[1]
os.makedirs(OUT,exist_ok=True)
BIRCH='#dfc194';CREAM='#f3ecdc';DOWEL='#d2ab74';RUBBER='#454a52'
T=FIT.PLY/25.4; E=T-.125   # the plywood, and how much it differs from the 1/8 in that the kits were drawn with
SW=T+FIT.SLOT_EXTRA/25.4; GR=FIT.ROD_IN_WHEEL/2/25.4+.02; PEG=FIT.PEG_IN_WOOD/25.4
if abs(E)<1e-9: E=0
def n(v):
    s=('%.4f'%v).rstrip('0').rstrip('.')
    return '0' if s in('','-0','0') else s
def I(v): 
    s=n(v); return '0' if s=='0' else s+' inch'
def P(*v): return '['+', '.join(I(x) for x in v)+']'
def V(v): return '['+', '.join((('%.5f'%x).rstrip('0').rstrip('.') if abs(x)>1e-9 else '0') for x in v)+']'
def poly(pts,c=0):
    return 'polygon(['+', '.join(P(*p) for p in pts)+']'+(', corner: '+('['+', '.join(I(v) for v in c)+']' if isinstance(c,list) else I(c)) if c else '')+')'
class Box(str): pass
def rc(x0,y0,x1,y1,c=0):
    s=Box(rc_(x0,y0,x1,y1,c));s.v=(x0,y0,x1,y1,c);return s
def is8(a,b): return abs(abs(b-a)-.125)<1e-6
def slotfit(s,plane):
    '''A slot drawn 1/8 in wide becomes as wide as the real sheet. The face that stays put is the one that the other panel is placed by'''
    if not isinstance(s,Box): return s
    x0,y0,x1,y1,c=s.v
    if is8(x0,x1):
        if abs(x0+x1)<1e-6: x0,x1=-SW/2,SW/2
        elif plane=='yz' or x0+x1<0: x0=x1-SW
        else: x1=x0+SW
    elif is8(y0,y1):
        if abs(y0+y1)<1e-6: y0,y1=-SW/2,SW/2
        elif plane=='yz': y1=y0+SW
        else: y0=y1-SW
    else: return s
    return rc_(x0,y0,x1,y1,c)
def tabfit(add):
    '''Tabs drawn 1/8 in longer than their panel reach through the real sheet'''
    if not isinstance(add[0],Box): return add
    X0,X1=add[0].v[0],add[0].v[2];out=[]
    for s in add:
        if isinstance(s,Box):
            x0,y0,x1,y1,c=s.v
            if abs(x1-X1-.125)<1e-6: x1=X1+T
            if abs(X0-x0-.125)<1e-6: x0=X0-T
            s=rc_(x0,y0,x1,y1,c)
        out.append(s)
    return out
def rc_(x0,y0,x1,y1,c=0):
    return 'rect(%s, %s, center: %s%s)'%(I(x1-x0),I(y1-y0),P((x0+x1)/2,(y0+y1)/2),(', corner: '+I(c) if c else ''))
def octo(x0,y0,x1,y1,c):
    'A box with 45 degree corners, which print without supports on any side'
    return poly([(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)])
def tear(x,y,d,ux,uy):
    'The flat-topped roof of a hole that prints sideways. (ux, uy) points up on the printer'
    r=d/2;q=lambda s,t:(x+s*uy+t*ux,y-s*ux+t*uy)
    return poly([(x,y),q(-.7071*r,.7071*r),q(-.4142*r,r),q(.4142*r,r),q(.7071*r,.7071*r)])
def bed(o,z,x): return '  // This side goes on the printer bed, so nothing needs supports\n  frame print_bed = '+pl(z,x,o)
def ci(x,y,d): return 'circle(d: %s, center: %s)'%(I(d),P(x,y))
def rep(shape,pts): return 'repeat(%s, at: [%s])'%(shape,', '.join(P(*p) for p in pts))
def slot(a,b,w,e=None): return 'slot(from: %s, to: %s, width: %s%s)'%(P(*a),P(*b),I(w),', end_width: '+I(e) if e else '')
def pl(z,x=None,o=(0,0,0)): return 'place(origin: %s, z: %s%s)'%(P(*o),V(z),', x: '+V(x) if x else '')
SEAT='  frame seat = '+pl((0,0,1),(1,0,0))
HUB='  frame hub = '+pl((1,0,0),(0,1,0))
files={}
def part(f,title,head,body,frames=(SEAT,)):
    files[f+'.part']='partdown 3\npart "%s" {\n%s\n%s\n%s\n}\n'%(title,'\n'.join('  '+h for h in head),body.strip('\n'),'\n'.join(frames))
def ply(f,title,plane,off,add,cut=(),color=BIRCH,why='Flat outline, cut on the laser',frames=(SEAT,),extra=''):
    add=tabfit(add);cut=[slotfit(c,plane) for c in cut]
    color=BIRCH  # the user wants every wooden part in natural wood color
    shapes=['    body = '+add[0]]+['    tab_%d = %s'%(i+1,a) for i,a in enumerate(add[1:])]
    cn=[]
    for i,c in enumerate(cut): shapes.append('    opening_%d = %s'%(i+1,c)); cn.append('opening_%d'%(i+1))
    tot=' + '.join(['body']+['tab_%d'%(i+1) for i in range(len(add)-1)])
    if cn: tot='('+tot+') - '+' - '.join(cn) if len(add)>1 else tot+' - '+' - '.join(cn)
    if len(add)>1 or cn: shapes.append('    outline = '+tot)
    part(f,title,['material "Birch plywood" (density: 680 kg/m3)','color "%s"'%color,'made by laser'+(' then coat' if color!=BIRCH else ''),'or made by cnc_router'],
     '  // %s\n  sketch plan on %s(%s) {\n%s\n  }\n  // The measured thickness of the sheet, from sizes.py. Every slot and tab follows it\n  panel = extrude(plan, %s)\n%s'%(why,plane,I(off) if n(off)!='0' else '0 inch','\n'.join(shapes),I(T),extra),frames)
def pr(color): return ['material "PLA"','color "%s"'%color,'made by print(walls: 3, infill: 20, supports: false)','or made by print(process: "SLS"), material "PA12"']
def tpu(color=RUBBER): return ['material "TPU 95A" (density: 1210 kg/m3)','color "%s"'%color,'made by print(walls: 2, infill: 15, supports: false)','or made by print(process: "SLS"), material "TPU 95A" (density: 1210 kg/m3)']
def bought(mat,color,des): return ['material '+mat,'color "%s"'%color,'bought','designation "%s"'%des]
RIBS='''  // Four ribs bite into the wooden dowel, so it holds with no glue
  sketch rib_plan on yz(%s) { ribs = spin(circle(d: 0.06 inch, center: [0.0831 inch, 0.0831 inch]), count: 4) }
  ribs = extrude(rib_plan, %s)
'''
def wheel(f,title,d,w,color,win=5,bore=.1875,hub=.4,pin=None,rimt=None,groove=None,boss=0):
    grip=abs(bore-.1875)<1e-6
    if grip: bore=.196
    R=d/2;rim=R-(rimt or max(.1,d*.09));t=w*.4;a=-w/2;b=w/2;c=.04
    pts=[(a,bore/2),(b+boss,bore/2),(b+boss,hub/2),(a+t,hub/2+.03),(a+t,rim),(b,rim),(b,R-c),(b-c,R),(a+c,R),(a,R-c)]
    mid=(hub/2+rim)/2+.01; wd=min((rim-hub/2)*.72,2*mid*math.sin(math.pi/win)*.8 if win else 9)
    body='''  // Half the wheel, spun round the axle. One side is flat, so it prints without supports
  sketch half on xy {
    section = %s
  }
  wheel = revolve(half, axis: x)
'''%poly(pts)
    if win: body+='''  // Round windows save plastic and make the turning easy to see
  sketch window_plan on yz {
    windows = spin(%s, count: %d)
  }
  windows = cut(window_plan)
'''%(ci(mid,0,wd),win)
    if grip: body+=RIBS%(I(a+t-.01),I(w-t+.01))+'''  // The slit lets the hub spring open onto the dowel
  sketch slit_plan on yz(%s) { slit = %s }
  slit = cut(slit_plan, depth: %s)
'''%(I(b+.02),rc(-.025,-hub/2-.02,.025,hub/2+.02),I(w-t+.02))
    if groove: body+='''  // The rib inside the rubber sits in this groove, so it can't walk off
  // why: 45 degree sides, so the rim prints without supports
  sketch groove_plan on xy { groove = %s }
  groove = cut(groove_plan, axis: x)
'''%grv(R,groove)
    fr=[HUB]
    if pin:
        body+='''  // why: this boss runs the full width of the wheel, so the end of the crank screw stays inside it
  sketch crank_plan on yz(%s) {
    pad = %s
    bore = circle(d: 2.6 mm, center: %s)
    ring = pad - bore
  }
  crank = extrude(crank_plan, %s)
'''%(I(a),ci(pin,0,.3),P(pin,0),I(w))
        fr.append('  frame pin = '+pl((1,0,0),(0,1,0),(w/2+.02,pin,0)))
    part(f,title,pr(color),body,fr)
def grv(R,g,b=.035): return poly([(-b-g-.05,R+.05),(-b,R-g),(b,R-g),(b+g+.05,R+.05)])
def tyre(f,title,d,inner,w,lugs,lw=.12):
    R=d/2
    part(f,title,tpu(),'''  // A flexible TPU tire that stretches over the rim and grips the floor
  sketch side on yz(%s) {
    band = %s
    lugs = spin(%s, count: %d)
    bore = circle(d: %s)
    outline = band + lugs - bore
  }
  tire = extrude(side, %s)
  // This rib snaps into the groove in the rim, so the tire stays on with no glue
  // why: 45 degree sides, so it prints without supports
  sketch rib_plan on xy { rib = %s }
  rib = revolve(rib_plan, axis: x)'''%(I(-w/2),'circle(d: %s)'%I(d-.1),rc(R-.09,-lw/2,R,lw/2),lugs,I(inner),I(w),poly([(-.075,inner/2+.03),(-.075,inner/2),(-.03,inner/2-.045),(.03,inner/2-.045),(.075,inner/2),(.075,inner/2+.03)])),(HUB,))
MM=1/25.4
TUBE=25*MM; ROD=100*MM; FACE=37.8*MM; HUBL=13.4*MM   # tube and rod lengths, a hub's inner face, a hub's length
GRIP3='''  // Three crush ribs, %s mm across, grip the smooth 3 mm rod
  sketch rib_plan on yz(%%s) { ribs = spin(circle(d: 0.04 inch, center: [%s, 0]), count: 3) }
  ribs = extrude(rib_plan, %%s)
'''%(n(FIT.ROD_IN_WHEEL),I(GR))
WW={}
def rod_wheel(f,title,d,w,color,win=5,hub=.4,pin=None,rimt=None,groove=None,through=False):
    '''A wheel for the 3 mm rod. Its closed hub stops the rod and covers the end'''
    WW[f]=w
    R=d/2;rim=R-(rimt or max(.1,d*.09));t=min(w*.4,.2);a=-w/2;b=w/2;c=.04;he=b if through else a+HUBL
    end=[(a,.065),(he,.065)] if through else [(a,.065),(a+.4853,.065),(a+.4853,0),(he,0)]
    pts=end+[(he,hub/2),(a+t,hub/2+.03),(a+t,rim),(b,rim),(b,R-c),(b-c,R),(a+c,R),(a,R-c)]
    mid=(hub/2+rim)/2+.01; wd=min((rim-hub/2)*.72,2*mid*math.sin(math.pi/win)*.8 if win else 9)
    body='''  // Half the wheel, spun round the axle. One side is flat, so it prints without supports
  // why: the hub is closed, so the wheel stops in the right place and no rod end is left bare
  sketch half on xy {
    section = %s
  }
  wheel = revolve(half, axis: x)
'''%poly(pts)
    if through: body=body.replace("  // why: the hub is closed, so the wheel stops in the right place and no rod end is left bare\n",'')
    if win: body+='''  // Round windows save plastic and make the turning easy to see
  sketch window_plan on yz {
    windows = spin(%s, count: %d)
  }
  windows = cut(window_plan)
'''%(ci(mid,0,wd),win)
    body+=GRIP3%(I(a+.04),I(.4))
    if groove: body+='''  // The rib inside the rubber sits in this groove, so it can't walk off
  // why: 45 degree sides, so the rim prints without supports
  sketch groove_plan on xy { groove = %s }
  groove = cut(groove_plan, axis: x)
'''%grv(R,groove)
    fr=[HUB]
    if pin:
        body+='''  // why: this boss runs the full width of the wheel, so the end of the crank screw stays inside it
  sketch crank_plan on yz(%s) {
    pad = %s
    bore = circle(d: 2.6 mm, center: %s)
    ring = pad - bore
  }
  crank = extrude(crank_plan, %s)
'''%(I(a),ci(pin,0,.3),P(pin,0),I(w))
        fr.append('  frame pin = '+pl((1,0,0),(0,1,0),(w/2+.02,pin,0)))
    part(f,title,pr(color),body,fr)
def up(x=0,y=0): return (x,y,E) if E or x or y else None   # for a print that stands on top of a panel
class Kit:
    def __init__(s,f,title,base=(0,0,0)): s.f=f;s.t=title;s.u=[];s.fr=[];s.j=[];s.fit=[];s.n=0;s.base=base;s.poses=[];s.group=None
    def use(s,name,file,**p):
        s.u.append('  use %s = part("%s.part"%s)'%(name,file,''.join(', %s: %s'%(k,I(v)) for k,v in p.items())))
    def frame(s,name,at,z=(0,0,1),x=None):
        s.fr.append('  frame %s = %s'%(name,pl(z,x,at)));return name
    def fix(s,name,file,at=None,z=(0,0,1),x=(1,0,0),fr='seat',parent=None,off=None,**p):
        s.use(name,file,**p)
        if parent is None and s.group:
            parent=s.group; off=None if at is None else pl(z,x,at)
        if parent is None:
            parent='kit' if at is None else s.frame(name+'_spot',at,z,x)
        s.j.append('  joint %s_fix = fixed(%s, %s.%s, same_way: true%s)'%(name,parent,name,fr,', offset_a: '+off if off else ''))
    def axle(s,name,y,z,lead=None,at=None,zd=(1,0,0),xd=(0,1,0),middle=False,tubes=None):
        '''A 3 x 100 mm rod in 25 mm lengths of PTFE tube. The tubes sit still in the plywood, trapped between the hubs'''
        c=at or (0,y,z)
        s.use(name,'axle_rod');s.frame(name+'_spot',c,zd,xd)
        t=', limit: -720..720 deg' if not lead else ', follows: %s, ratio: %s'%lead
        s.j.append('  joint %s_turn = revolute(%s_spot, %s.hub, same_way: true%s)'%(name,name,name,t))
        for i,o in enumerate(tubes if tubes is not None else ((-TUBE,TUBE) if middle else (-TUBE,0,TUBE))):
            s.fix('%s_tube_%d'%(name,i+1),'ptfe_tube',at=tuple(c[q]+zd[q]*o for q in range(3)),z=zd,x=xd,fr='hub')
        return name+'_turn'
    def wheels(s,ax,file,tyre=None,twist=None):
        x=FACE+WW[file]/2
        s.fix(ax+'_right',file,fr='hub',parent=ax+'.hub',off=pl((0,0,1),twist or (1,0,0),(0,0,x)))
        s.grip(ax,ax+'_right',.1);s.grip(ax,ax+'_left',.1)
        s.fix(ax+'_left',file,fr='hub',parent=ax+'.hub',off=pl((0,0,-1),(1,0,0),(0,0,-x)))
        if tyre:
            s.fix(ax+'_tire_right',tyre,fr='hub',parent=ax+'_right.hub');s.fix(ax+'_tire_left',tyre,fr='hub',parent=ax+'_left.hub')
    def screw(s,at,z,into=None,length=None):  # one screw for everything: M3 x 12
        s.n+=1;nm='screw_%d'%s.n
        s.fix(nm,'m3_screw',at=at,z=z,x=(0,1,0) if abs(z[0])>.5 else (1,0,0))
        if into: s.fit.append('  fit thread_%d = threaded(%s, %s)'%(s.n,nm,into))
    def grip(s,x,y,by=.25):
        s.g=getattr(s,'g',0)+1;s.fit.append('  fit grip_%d = %s, by: %s mm)'%(s.g,'pinched(%s, %s'%(y,x) if by in(.12,.3) else 'pressed(%s, %s'%(x,y),n(by)))  # flat grips are pinched, round ones pressed
    def cap(s,on,at,z=(0,0,1),x=(1,0,0),parent=None):
        s.c=getattr(s,'c',0)+1;nm='cap_%d'%s.c
        if parent: s.fix(nm,s.f+'_cap',parent=parent,off=pl(z,x,at))
        else: s.fix(nm,s.f+'_cap',at=at,z=z,x=x)
        s.grip(on,nm,.12)
    def doll(s,name,x,y,z):
        s.fix(name+'_cup','doll_cup',at=(x,y,z));s.fix(name,'peg_doll',at=(x,y,z+.38));s.grip(name,name+'_cup',.2)
        s.screw((x,y,z-T),(0,0,-1),name+'_cup')
    def pin(s,name,length,head,parent,off,soff):
        """A printed pivot pin, held by one M3 x 12 from the other side of the plywood"""
        s.fix(name,'pivot_pin',fr='hub',length=length,head=head,**(dict(parent=parent,off=pl(*off)) if parent else dict(at=off[2],z=off[0],x=off[1])))
        s.n+=1;nm='screw_%d'%s.n
        s.fix(nm,'m3_screw',**(dict(parent=parent,off=pl(*soff)) if parent else dict(at=soff[2],z=soff[0],x=soff[1])))
        s.fit.append('  fit thread_%d = threaded(%s, %s)'%(s.n,nm,name))
    def spacer(s,name,y,z,half,outer=None,file='standoff'):
        outer=half+T
        s.fix(name,file,at=(0,y,z),z=(1,0,0),x=(0,1,0),fr='hub',length=2*half)
        s.screw((outer,y,z),(1,0,0),name);s.screw((-outer,y,z),(-1,0,0),name)
    def sides(s,file,x0,x1):
        s.fix('side_right',file,at=(x0,0,0));s.fix('side_left',file,at=(-x1,0,0))
    def write(s):
        b=s.base
        files[s.f+'.asm']='partdown 3\nassembly "%s" {\n%s\n\n  // Where each piece goes. The front is toward -Y\n  frame kit = %s\n  // The middle of the kit, for placing it on the table\n  frame middle = %s\n%s\n\n%s\n%s\n}\n'%(s.t,'\n'.join(s.u),pl((0,0,1),(1,0,0)),pl((0,0,1),(1,0,0),b),'\n'.join(s.fr),'\n'.join(s.j),'\n'.join(s.fit))
        kits.append(s)
kits=[]
# ---------- shared hardware
part('axle_rod','Axle rod',['material "304 stainless"','color "#aeb4ba"','bought','designation "3 x 100 mm stainless steel rod"'],'''  // why: one ready-cut length for every axle, so nobody saws or files steel
  sketch end on yz(-50 mm) { rod = circle(d: 3 mm) }
  rod = extrude(end, 100 mm)
  tip = chamfer(edges(rod.start + rod.end, rod.sides), 0.25 mm)''',(HUB,))
part('ptfe_tube','Axle tube',['material "PTFE" (density: 2200 kg/m3)','color "#f6f8fa"','bought','designation "3D printer PTFE tube, 3 mm ID x 4 mm OD, cut to 25 mm"'],'''  // why: a slippery sleeve for the rod. Every one is 25 mm, so the cutting jig has a single setting
  sketch end on yz(-12.5 mm) {
    outside = circle(d: 4 mm)
    // Drawn 0.1 mm over its 3 mm size, the clearance that the rod needs to spin
    inside = circle(d: 3.1 mm)
    ring = outside - inside
  }
  tube = extrude(end, 25 mm)''',(HUB,))
part('axle_cap','Axle end cap',tpu(CREAM),'''  // Closes a rod end that has no wheel, and keeps the tube in place
  sketch half on xy { section = %s }
  cap = revolve(half, axis: x)'''%poly([(0,FIT.ROD_IN_CAP/50.8),(.4853,FIT.ROD_IN_CAP/50.8),(.4853,0),(.5276,0),(.5276,.17),(.46,.24),(0,.24)]),(HUB,))
part('dowel','Dowel',['material "Birch" (density: 670 kg/m3)','color "%s"'%DOWEL,'made by saw','or bought','designation "3/16 in birch dowel"','param length = 3 inch in 0.5..12 inch "Length"','param d = 0.1875 inch in 0.1..0.3 inch "Diameter"'],
'''  // A round wooden rod for the mast and yards
  sketch end on yz(-length / 2) { rod = circle(d: d) }
  rod = extrude(end, length)''',(HUB,))
part('m3_screw','M3 screw',['material "304 stainless"','color "#b9bec4"','bought','designation "M3 x 12 mm button head screw, 2 mm hex"','// why: the user wants one screw for all ten kits, so every joint is sized for this length','param length = 12 mm in 6..30 mm "Length"'],
'''  // The head sits on the plywood and the shank goes in
  sketch head_plan on xy {
    head = circle(d: 5.6 mm)
    socket = ngon(6, across: 2 mm)
    outline = head - socket
  }
  head = extrude(head_plan, 2 mm)
  sketch shank_plan on xy(0.5 mm) { shank = circle(d: 3 mm) }
  shank = extrude(shank_plan, length + 0.5 mm, down: true)''')
def tube(f,title,od,bore,flat=False):
    wall=octo(-od/2,-od/2,od/2,od/2,od*.2929) if flat else 'circle(d: %s)'%I(od)
    why='why: eight flat sides, so it prints lying down. That is stronger than standing up, and needs no brim or supports' if flat else 'A plain tube, printed standing up'
    side=bed((0,0,-od/2),(0,0,-1),(1,0,0)) if flat else '  frame print_bed = place(origin: [length / 2, 0, 0], z: [1, 0, 0], x: [0, 1, 0])'
    part(f,title,pr(CREAM)+['param length = 1 inch in 0.05..3 inch "Length"'],
'''  // %s
  sketch end on yz(-length / 2) {
    wall = %s
    bore = circle(d: %s)
    ring = wall - bore
  }
  tube = extrude(end, length)'''%(why,wall,bore),(HUB,side))
tube('standoff','Standoff',.32,'2.6 mm',True)
tube('spacer','Spacer',.48,'0.315 inch')
part('pivot_pin','Pivot pin',pr(CREAM)+['param length = 0.3 inch in 0.1..1 inch "Shaft length"','param head = 0.1 inch in 0.06..0.3 inch "Head thickness"'],
'''  // why: a printed pin lets the same M3 x 12 screw hold everything that spins, with no long screws or lock nuts
  sketch shaft_plan on yz { shaft = circle(d: 0.3 inch) }
  shaft = extrude(shaft_plan, length + 0.01 inch)
  sketch head_plan on yz(length) { head_disc = circle(d: 0.46 inch) }
  head_disc = extrude(head_plan, head)
  bore = hole(shaft.left, at: [0, 0], d: 2.6 mm, depth: 0.36 inch)''',(HUB,))
part('peg_doll','Peg doll',bought('"Birch" (density: 670 kg/m3)','#e6c79c','1-3/8 in wooden peg doll'),
'''  // A plain craft-shop peg doll. Kids draw the face
  sketch half on xz {
    body = %s
  }
  body = revolve(half, axis: y)
  sketch head_half on xz {
    head = path([0, 0.8 inch], arc([0, 1.36 inch], through: [0.28 inch, 1.08 inch]))
  }
  head = revolve(head_half, axis: y)'''%poly([(0,0),(.29,0),(.3,.03),(.3,.1),(.2,.86),(0,.86)]))
part('doll_cup','Doll cup',tpu(CREAM),
'''  // A soft cup that grips the doll. One screw comes up through the deck
  sketch plan on xy { rim = circle(d: 0.8 inch) }
  cup = extrude(plan, 0.62 inch)
  soft = fillet(edges(cup.top, cup.sides), 0.05 inch)
  socket = hole(cup.top, at: [0, 0], d: 0.59 inch, depth: 0.24 inch)
  mount = hole(cup.bottom, at: [0, 0], d: 2.6 mm, depth: 0.355 inch)''')
def tab(c,p,base,flip=None,fit=True):
    if fit: p+=E   # the far face of the panel that it goes through
    # an arrow-shaped plywood tab through a panel whose outer face is at p. A TPU cap snaps over it
    pts=[(c-.2,base),(c+.2,base),(c+.2,p),(c+.165,p+.04),(c+.2,p+.13),(c+.17,p+.2),(c-.17,p+.2),(c-.2,p+.13),(c-.165,p+.04),(c-.2,p)]
    if flip: pts=[(flip*v,u) for u,v in pts]
    return poly(pts)
def capfile(kit,color):
    part(kit+'_cap','Snap cap',tpu(color),'''  // why: the user wants no glue. This soft cap pushes over an arrow-shaped plywood tab and locks the panel under it
  sketch plan on xy { outline = rect(0.32 inch, 0.58 inch, corner: 0.1 inch) }
  cap = extrude(plan, 0.27 inch)
  soft = fillet(edges(cap.top, cap.sides), 0.05 inch)
  // The pocket has the tab's shape, a hair thinner than the sheet, so it grips
  sketch pocket_plan on yz(%s) { pocket = %s }
  pocket = cut(pocket_plan, depth: %s)'''%(I((T+FIT.CAP_POCKET/25.4)/2),tab(0,0,-.05,fit=False),I(T+FIT.CAP_POCKET/25.4)))
part('battery_box','2 x AA battery box',['mass 60 g','color "#33363a"','bought','designation "2 x AA holder with screwed lid, switch and leads"'],
'''  // rough: a typical covered holder, 2.7 x 1.4 x 0.75 in
  sketch plan on xy { outline = rect(1.4 inch, 2.7 inch, corner: 0.08 inch) }
  box = extrude(plan, 0.75 inch)
  soft = fillet(edges(box.top, box.sides), 0.05 inch)
  // The switch
  sketch switch_plan on box.top { knob = rect(0.18 inch, 0.3 inch, center: [0, 0.8 inch]) }
  knob = extrude(switch_plan, 0.08 inch)''')
def led(f,title,color):
    part(f,title,['mass 0.3 g','color "%s"'%color,'bought','designation "5 mm LED, prewired for 3 V"'],
'''  // The dome points along +X
  sketch half on xy {
    half = path([-0.2 inch, 0], line([0.24 inch, 0]), arc([0.14 inch, 0.1 inch], center: [0.14 inch, 0], way: ccw), line([-0.16 inch, 0.1 inch]), line([-0.16 inch, 0.115 inch]), line([-0.2 inch, 0.115 inch]))
  }
  lamp = revolve(half, axis: x)''',(HUB,))
led('led_white','White LED','#fff3bf');led('led_red','Red LED','#ff4b3e')
part('axle_block','Axle block',pr(CREAM),
'''  // Hangs under a deck and holds an axle 0.35 in below it
  sketch side on yz(-0.2 inch) {
    foot = rect(1.1 inch, 0.38 inch, center: [0, 0.16 inch], corner: 0.06 inch)
    ear = slot(from: [0, 0], to: [0, 0.1 inch], width: 0.46 inch)
    bore = circle(d: 4.3 mm)
    outline = foot + ear - bore
  }
  block = extrude(side, 0.4 inch)
  // Two screws come down through the deck
  screws = hole(xy(0.35 inch), at: [[0, -0.42 inch], [0, 0.42 inch]], d: 2.6 mm)''',(HUB,))
def plaque(num,name,color):
    part('plaque_%d'%num,'%d %s'%(num,name),['material "Birch plywood" (density: 680 kg/m3)','color "%s"'%BIRCH,'made by laser then engrave','or made by cnc_router'],
'''  // A name tile for the display table, not part of the kit
  sketch plan on xy { tile = rect(6 inch, 0.8 inch, corner: 0.12 inch) }
  tile = extrude(plan, '''+I(T)+''')
  sketch words on tile.top { words = text("%d  %s", height: 0.3 inch, font: bold, at: [0, -0.15 inch], align: center) }
  letters = cut(words, depth: 0.03 inch)
  color letters.floor "#7a5232"'''%(num,name.upper()))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kits.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'jig.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'swaps.py')).read())
def fits(t):
    'The screw, tube, pin and motor holes in the prints, from sizes.py'
    soft='material "TPU 95A"' in t.split('or made by')[0]
    for a,b in(('2.6 mm',n(FIT.SCREW_IN_TPU if soft else FIT.SCREW_IN_PLA)+' mm'),('d: 4.3 mm','d: %s mm'%n(FIT.TUBE_IN_PRINT)),('rect(3.6 mm, 8 mm)','rect(%s mm, 8 mm)'%n(FIT.MOTOR_FLATS)),('0.315 inch',I(PEG))): t=t.replace(a,b)
    return t
for f in list(files):
    if f.endswith('.part'): files[f]=fits(files[f])
for f,t in files.items():
    open(os.path.join(OUT,f+'.txt'),'w').write(t)
print(len(files),'files')
names=['Rubber-band dragster','Sail car','Side-rod locomotive','Gear helicopter','Light-up night bus','Syringe dump truck','Toy tank','Paddle boat','Moon rover','Cable car']
cols=['RED','SKY','BLUE','PURPLE','YEL','ORG','GRN','TURQ','MAG','LIME']
BACK=10.2  # why: this leaves room for the swap parts in front of the back row's signs
m=[];fr=[];jj=[]
for i,kk in enumerate(kits):
    plaque(i+1,names[i],globals()[cols[i]])
    x=(i%5-2)*10; y=-6.7 if i<5 else BACK
    m.append('  use %s = assembly("%s.asm")\n  use sign_%d = part("plaque_%d.part")'%(kk.f,kk.f,i+1,i+1))
    fr.append('  frame place_%d = %s\n  frame sign_place_%d = %s'%(i+1,pl((0,0,1),(1,0,0),(x,y,0)),i+1,pl((0,0,1),(1,0,0),(x,y-5.6,0))))
    jj.append('  joint stand_%d = fixed(place_%d, %s.middle, same_way: true)\n  joint sign_stand_%d = fixed(sign_place_%d, sign_%d.seat, same_way: true)'%(i+1,i+1,kk.f,i+1,i+1,i+1))
    # Each kit's swap parts lie in front of its sign, with their own small tile
    m.append('  use swap_%s = assembly("swap_%s.asm")\n  use swap_tile_%d = part("swap_tile.part")'%(kk.f,kk.f,i+1))
    fr.append('  frame swap_place_%d = %s\n  frame swap_tile_place_%d = %s'%(i+1,pl((0,0,1),(1,0,0),(x,y-7.9,0)),i+1,pl((0,0,1),(1,0,0),(x-1.7,y-6.4,0))))
    jj.append('  joint swap_stand_%d = fixed(swap_place_%d, swap_%s.set, same_way: true)\n  joint swap_tile_stand_%d = fixed(swap_tile_place_%d, swap_tile_%d.seat, same_way: true)'%(i+1,i+1,kk.f,i+1,i+1,i+1))
# The staff tool stands to the right of the kits, clear of both rows
plaque(11,'Staff tool: tube cutter','GRN')
files['plaque_11.part']=files['plaque_11.part'].replace('11  STAFF','STAFF').replace('height: 0.3 inch','height: 0.24 inch')
m.append('  use tube_cutter = assembly("ptfe_jig.asm")\n  use sign_11 = part("plaque_11.part")')
fr.append('  // The staff tool, clear of both rows\n  frame place_11 = %s\n  frame sign_place_11 = %s'%(pl((0,0,1),(1,0,0),(35,-6.7,0)),pl((0,0,1),(1,0,0),(35,-12.3,0))))
jj.append('  joint stand_11 = fixed(place_11, tube_cutter.middle, same_way: true)\n  joint sign_stand_11 = fixed(sign_place_11, sign_11.seat, same_way: true)')
open(os.path.join(OUT,'main.asm.txt'),'w').write('partdown 3\nassembly "Ten STEM vehicle kits" {\n%s\n\n  // Two rows of five on a table, 10 in apart\n%s\n\n%s\n}\n'%('\n'.join(m),'\n'.join(fr),'\n'.join(jj)))
# which face goes on the printer bed, where it saves supports (origin, outward direction)
for f,y,sg,z in(('bus_hood',-83.31,1,31.9),('heli_nose',-48.77,1,38.2),('tank_nose',-51.31,1,30.9)):  # noqa
    files[f+'.part']=files[f+'.part'].rstrip()[:-1]+'  // This face goes on the printer bed, so it prints without supports\n  frame print_bed = place(origin: [0, %s mm, %s mm], z: [0, %d, 0], x: [1, 0, 0])\n}\n'%(y,z,sg)
# the dragster's own copies of shared shapes, so Build it can count one kit's worth
files['drag_post.part']=files['standoff.part'].replace('part "Standoff"','part "Dragster post"')
files['drag_spool.part']=files['drag_spool.part'].rstrip()[:-1]+'  // Printed standing on its end, so the peg is strong\n  frame print_bed = place(origin: [0.472 inch, 0, 0], z: [1, 0, 0], x: [0, 1, 0])\n}\n'
files['heli_rotor_hub.part']=files['heli_rotor_hub.part'].rstrip()[:-1]+'  // Printed upside down, on its wide top\n  frame print_bed = place(origin: [0, 0, 0], z: [1, 0, 0], x: [0, 1, 0])\n}\n'
for f,t in files.items(): open(os.path.join(OUT,f+'.txt'),'w').write(t)
