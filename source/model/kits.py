AX=FIT.TUBE_IN_WOOD/25.4; SC=FIT.SCREW_IN_WOOD/25.4  # axle clearance hole, M3 clearance hole
DOT=.07
def rod(x,y,dx=0,dy=.22): return ci(x,y,AX),ci(x+dx,y+dy,DOT)   # a rod hole, and the dot that marks it
RED='#e4412f';SKY='#35a0dc';BLUE='#2f59b8';PURPLE='#7b4fc2';YEL='#f7b81c';ORG='#f07f1e';GRN='#569c48';TURQ='#16b0a2';MAG='#d43f8c';LIME='#a8c62f'
def solid(f,title,color,half,prof,c=.1,extra='',frames=(SEAT,),head=None,fil=.08,down=0):
    # down: the edge of the side view that lies on the printer bed. Its corners stay sharp and get a 45 degree bevel
    c=[0 if i in(down,(down+1)%len(prof)) else c for i in range(len(prof))]
    part(f,title,head or pr(color),'''  // The side view, made as wide as the body
  sketch side on yz(%s) { profile = %s }
  body = extrude(side, %s)
  // Bevels for small hands. 45 degrees prints without supports
  soft = chamfer(edges(body.start + body.end + body.side(profile.edge[%d]), body.sides), %s)
%s'''%(I(-half),poly(prof,c),I(2*half),down,I(fil),extra),frames)
# ================= 1 dragster
DR=1.19  # why: the inside face of each rail. This wide, the wood holds the rear rod close to the wheels, so a hard lean bends it less than half as much. It also leaves a gap of 4.4 mm beside each wheel, under 5 mm, too thin for a fingertip
k=Kit('dragster','Rubber-band dragster')
ply('drag_rail','Dragster side rail','yz',0,[poly([(-3.9,.42),(-3.6,.38),(3.3,.95),(3.55,1.3),(3.55,3.2),(2.95,3.2),(2.3,2.1),(1.1,2.1),(.1,2),(-3.2,.9),(-3.9,.75)],.12),tab(3.25,3.325,3.1)],
 [*rod(-3.3,.625,.22,0),*rod(2.7,1.5,-.22,0),rc(-.7,1.49,-.3,1.615),rc(.1,1.49,.5,1.615),ci(-2.7,.66,SC),ci(1.7,1.87,SC),ci(3.25,2.3,SC),poly([(-2.2,.72),(-1.2,.82),(-1.2,1.15),(-2.2,.93)],.06)],why='Slots take the floor and the wing. Round holes take axles and screws')
ply('drag_floor','Dragster floor','xy',1.49,[rc(-DR,-.9,DR,.6),rc(-DR-.125,-.7,DR+.125,-.3),rc(-DR-.125,.1,DR+.125,.5)],[ci(0,-.5,SC)],why='Tabs lock into both side rails')
ply('drag_wing','Dragster wing','xy',3.2,[rc(-1.7,2.55,1.7,3.75,.25)],[rc(DR,3.05,DR+.125,3.45),rc(-DR-.125,3.05,-DR,3.45)],color=RED,why='The rails poke up through the two slots')
solid('drag_cockpit','Dragster cockpit',RED,.46,[(-.88,1.615),(.58,1.615),(.58,2.39),(.0,2.34),(-.3,2.17),(-.88,1.89)],.08,'''  // The peg doll drops in here
  sketch seat_plan on xy(2.59 inch) { seat_hole = circle(d: 0.65 inch, center: [0, 0.22 inch]) }
  seat_hole = cut(seat_plan, depth: 0.75 inch)
  mount = hole(body.side(profile.edge[0]), at: [0, -0.5 inch, 1.615 inch], d: 2.6 mm, depth: 0.36 inch)''')
part('drag_spool','Winding hook',pr(CREAM),'''  // Slides to the middle of the rear axle. The rubber band hooks over the peg and winds on
  // why: it prints standing on its right end, so everything that sticks out grows at 45 degrees and needs no supports
  sketch half on xy {
    section = %s
  }
  spool = revolve(half, axis: x)
  // The peg has a brace on one side, so it is strong and needs no supports
  sketch peg_plan on xz(-0.06 inch) { peg = %s }
  peg = extrude(peg_plan, 0.12 inch)
  // why: the rod is smooth steel, so one M3 x 12 screw pinches it. This post hides the whole screw
  sketch post_plan on xy(-0.1 inch) { post = %s }
  post = extrude(post_plan, 0.43 inch, down: true)
  pinch = hole(post.end, at: [0.36 inch, 0], d: 2.6 mm, depth: 0.47 inch)'''%(poly([(-.472,.063),(.472,.063),(.472,.2),(.44,.2),(.3,.34),(.22,.34),(.16,.14),(-.22,.14),(-.42,.34),(-.44,.34),(-.472,.31)]),poly([(-.06,.08),(.22,.08),(.22,.2),(.06,.36),(-.06,.36)],[0,0,0,.03,.03]),poly([(.472,-.11),(.472,.11),(.28,.11),(.25,.08),(.25,-.08),(.28,-.11)])),(HUB,))
part('rubber_band','Rubber band',['material "Rubber" (density: 930 kg/m3)','color "#c98f4a"','bought','designation "#19 rubber band, 3-1/2 x 1/16 in"'],'''  // why: thin, on a slim spool, so the tires grip and don't spin. It pulls on the top of the hook, so the car drives forward. The floor sits high enough to clear it
  sketch loop on yz(-0.03 inch) {
    outside = %s
    inside = %s
    loop = outside - inside
  }
  loop = extrude(loop, 0.0625 inch)'''.replace('sketch loop on','sketch loop_plan on').replace('extrude(loop,','extrude(loop_plan,')%(slot((-2.7,.66),(2.56,1.77),.44,.12),slot((-2.7,.66),(2.42,1.73),.34,.04)))
rod_wheel('drag_front_wheel','Dragster front wheel',1.25,.3,CREAM,5)
rod_wheel('drag_rear_wheel','Dragster rear rim',2.6,.5,CREAM,6,hub=.44,groove=.05)
tyre('drag_tire','Dragster TPU tire',3.0,2.6,.5,30,.14)
k.sides('drag_rail',DR,DR+T);k.fix('floor','drag_floor');k.fix('wing','drag_wing');k.fix('cockpit','drag_cockpit',at=up());k.fix('band','rubber_band')
k.fix('driver','peg_doll',at=(0,.22,1.84+E))
for i,(y,z) in enumerate([(-2.7,.66),(1.7,1.87),(3.25,2.3)]): k.spacer('standoff_%d'%(i+1),y,z,DR,DR+T,file='drag_post')
r=k.axle('rear_axle',2.7,1.5,middle=True);k.wheels('rear_axle','drag_rear_wheel',tyre='drag_tire');k.fix('hook','drag_spool',fr='hub',parent='rear_axle.hub')
capfile('dragster',RED)
for s_,o_ in((1,'right'),(-1,'left')): k.cap('side_'+o_,(s_*(DR+T/2),3.25,3.2+T))
k.axle('front_axle',-3.3,.625,lead=(r,2.4));k.wheels('front_axle','drag_front_wheel')
k.screw((0,-.5,1.49),(0,0,-1),'cockpit',.3)
k.n+=1;k.fix('screw_%d'%k.n,'m3_screw',parent='hook.hub',off=pl((0,-1,0),(1,0,0),(0,-.53,.36)));k.fit.append('  fit thread_%d = threaded(screw_%d, hook)'%(k.n,k.n));k.grip('rear_axle','screw_%d'%k.n,.3)
k.write()
# ================= 2 sail car
k=Kit('sail_car','Sail car')
ply('sail_deck','Sail car deck','xy',1.35,[poly([(-1,-3.95),(1,-3.95),(1.5,-3.4),(1.5,-1.6),(1.4,1.4),(1.4,2.7),(.7,3.4),(-.7,3.4),(-1.4,2.7),(-1.4,1.4),(-1.5,-1.6),(-1.5,-3.4)],.25)],
 [rc(-.62,-3.72,.62,-1.48,.1),rep('circle(d: 0.134 inch)',[(1.1,-3.02),(1.1,-2.18),(-1.1,-3.02),(-1.1,-2.18),(1.13,1.58),(1.13,2.42),(-1.13,1.58),(-1.13,2.42),(.35,-.6),(-.35,-.6),(0,1.0)])],why='One flat deck. The front wheel turns in the long slot')
rod_wheel('sail_wheel','Sail car wheel',2,.3,CREAM,5)
rod_wheel('sail_front_wheel','Sail car front roller',2,TUBE,CREAM,5,through=True)
part('mast_step','Mast step',pr(SKY),'''  // Holds the mast upright. Two screws through the deck
  sketch foot_plan on xy(1.475 inch) { foot = slot(from: [-0.35 inch, -0.6 inch], to: [0.35 inch, -0.6 inch], width: 0.6 inch) }
  foot = extrude(foot_plan, 0.39 inch)
  sketch low on xy(1.6 inch) { low = circle(d: 0.52 inch, center: [0, -0.57 inch]) }
  sketch high on xy(2.6 inch) { high = circle(d: 0.46 inch, center: [0, -0.57 inch]) }
  tower = loft([low, high])
  bore = hole(tower.end, at: [0, -0.57 inch, 2.6 inch], d: 0.254 inch, depth: 1.02 inch)
  // why: one side screw bites the mast, so it needs no glue and lifts out for storage. It points to the right, where nothing blocks the driver
  sketch boss_plan on xy(1.8 inch) { boss = rect(0.59 inch, 0.34 inch, center: [0.295 inch, -0.57 inch], corner: 0.04 inch) }
  boss = extrude(boss_plan, 0.4 inch)
  bore_again = hole(xy(2.3 inch), at: [[0, -0.57 inch]], d: 0.254 inch, depth: 0.7 inch)
  sketch lock_plan on yz(0.6 inch) { lock = circle(d: 2.6 mm, center: [-0.57 inch, 2.02 inch]) }
  lock = cut(lock_plan, depth: 0.6 inch)
  mounts = hole(foot.bottom, at: [[-0.35 inch, -0.6 inch, 1.475 inch], [0.35 inch, -0.6 inch, 1.475 inch]], d: 2.6 mm, depth: 0.355 inch)''')
files['mast_dowel.part']=files['dowel.part'].replace('part "Dowel"','part "Mast dowel"').replace('3/16 in birch dowel','1/4 in birch dowel').replace('0.1875 inch in 0.1..0.3 inch','0.25 inch in 0.1..0.3 inch').replace('// A round wooden rod for the yards','// why: thicker than the yards. A push at the top bends it, and 1/4 in is more than twice as strong as 3/16 in')
assert files['mast_dowel.part'].count('1/4 in')==2 and '0.25 inch' in files['mast_dowel.part']
part('yard_clip','Yard clip',tpu(SKY),'''  // Slides on the mast and grips the yard, so the sail can be set higher or lower
  sketch plan on xy(-0.2 inch) {
    block = rect(0.5 inch, 0.62 inch, center: [0, -0.1 inch], corner: 0.08 inch)
    mast = circle(d: 0.238 inch)
    outline = block - mast
  }
  clip = extrude(plan, 0.4 inch)
  // why: a flat-topped hole, so it prints without supports
  sketch yard_plan on yz {
    round_hole = circle(d: 0.178 inch, center: [-0.25 inch, 0])
    roof = %s
    yard = round_hole + roof
  }
  yard = cut(yard_plan)'''%tear(-.25,0,.178,0,1),(SEAT,bed((0,-.1,-.2),(0,0,-1),(1,0,0))))
part('sail','Sail',['material "Cardstock" (density: 700 kg/m3)','color "%s"'%SKY,'made by papercraft','or bought','param width = 4.4 inch in 3..4.4 inch "Sail width"','param tall = 5.49 inch in 3..6 inch "Sail height"'],'''  // why: 0.25 mm is ordinary 65 lb card, so one sheet makes a sail with nothing glued
  // A card sail bowed forward by the wind. Kids cut their own shapes and race them
  sketch curve on xy(2.88 inch) {
    curve = stroke([-width / 2, -0.66 inch], arc([width / 2, -0.66 inch], through: [0, -1.6 inch]), width: 0.01 inch)
  }
  sail = extrude(curve, tall)
  // A window to see through
  sketch window_plan on xz { window = circle(d: 1.5 inch, center: [0, 5.6 inch]) }
  window = cut(window_plan)
  // why: the yards poke through these punched holes and the soft balls keep the card on, with no tape or glue
  sketch yard_plan on yz { yard_holes = circle(d: 0.21 inch, center: [-0.82 inch, 3.25 inch]) + circle(d: 0.21 inch, center: [-0.82 inch, 8 inch]) }
  yard_holes = cut(yard_plan)''')
part('soft_cap','Soft cap',tpu(SKY)+['param size = 0.7 inch in 0.3..1 inch "Ball size"'],'''  // why: a thin dowel end is an eye hazard, so every loose end on the mast gets a soft TPU ball
  sketch half on xz { half = path([0, 0], line([size * 0.42, 0]), arc([0, size * 0.95], through: [size * 0.5, size * 0.45])) }
  ball_cap = revolve(half, axis: y)
  bore = hole(ball_cap.bottom, at: [0, 0], d: 0.178 inch, depth: size * 0.55)''')
part('mast_top','Mast top',tpu(SKY),'''  // why: too wide to go into an eye, soft, and held by a screw, so it can't be pulled off the mast
  sketch half on xz { half = path([0, 0], line([0.86 inch, 0]), line([0.9 inch, 0.04 inch]), line([0.9 inch, 0.08 inch]), arc([0, 0.8 inch], through: [0.5 inch, 0.6528 inch])) }
  dome = revolve(half, axis: y)
  bore = hole(dome.bottom, at: [0, 0], d: 0.238 inch, depth: 0.58 inch)
  // The screw goes in from the back. Its head sits deep in this pocket
  sketch pocket_plan on xz(-0.58 inch) {
    round_pocket = circle(d: 0.25 inch, center: [0, 0.29 inch])
    roof = %s
    pocket = round_pocket + roof
  }
  pocket = cut(pocket_plan, depth: 0.5 inch)
  sketch lock_plan on xz { lock = circle(d: 2.6 mm, center: [0, 0.29 inch]) }
  lock = cut(lock_plan, depth: 0.6 inch)'''%tear(0,.29,.25,0,1),(SEAT,bed((0,0,0),(0,0,-1),(1,0,0))))
k.fix('mast_cap','mast_top',at=(0,-.57,8.22+E))
for z_,n_ in ((3.25,'low'),(8.0,'high')):
    for s_,m_ in ((1,'right'),(-1,'left')): k.fix('%s_cap_%s'%(n_,m_),'soft_cap',at=(s_*2.3,-.82,z_+E),z=(s_,0,0),x=(0,1,0),size=.62)
k.fix('deck','sail_deck');k.fix('mast_step','mast_step',at=up());k.fix('sail','sail',at=up())
k.fix('mast','mast_dowel',at=(0,-.57,5.2+E),z=(0,0,1),x=(1,0,0),fr='hub',length=7.2)
for nm,z in (('low',3.25),('high',8.0)):
    k.fix(nm+'_clip','yard_clip',at=(0,-.57,z+E));k.fix(nm+'_yard','dowel',at=(0,-.82,z+E),z=(1,0,0),x=(0,1,0),fr='hub',length=5.28)
r=k.axle('rear_axle',2,1);k.wheels('rear_axle','sail_wheel')
k.axle('front_axle',-2.6,1,lead=(r,1),middle=True);k.fix('front_wheel','sail_front_wheel',fr='hub',parent='front_axle.hub')
for s_,o_ in((1,'right'),(-1,'left')): k.fix('front_end_'+o_,'axle_cap',fr='hub',parent='front_axle.hub',off=pl((0,0,s_),(1,0,0),(0,0,s_*FACE)));k.grip('front_axle','front_end_'+o_,.2)
for nm,x,y in (('fr',1.1,-2.6),('fl',-1.1,-2.6),('rr',1.13,2),('rl',-1.13,2)):
    k.fix('block_'+nm,'axle_block',at=(x,y,1),z=(1,0,0),x=(0,1,0),fr='hub')
    for d in (-.42,.42): k.screw((x,y+d,1.35+T),(0,0,1),'block_'+nm,.3)
for x in (-.35,.35): k.screw((x,-.6,1.35),(0,0,-1),'mast_step',.25)
k.doll('sailor',0,1.0,1.35+T)
k.screw((.59,-.57,2.02+E),(1,0,0),'mast_step');k.grip('mast','screw_%d'%k.n,.3)
k.screw((0,.01,8.51+E),(0,1,0),'mast_cap');k.grip('mast','screw_%d'%k.n,.3);k.grip('mast','mast_cap',.2);k.grip('front_axle','front_wheel',.1)
for n_ in('low','high'):
    k.grip('mast',n_+'_clip',.2);k.grip(n_+'_yard',n_+'_clip',.2)
    for m_ in('right','left'): k.grip(n_+'_yard','%s_cap_%s'%(n_,m_),.2)
k.write()
# ================= 3 locomotive
k=Kit('locomotive','Side-rod locomotive',(0,-.3,0))
ply('loco_side','Locomotive side','yz',0,[rc(-3,.5,3.2,1.9,.12),rc(1.3,.9,3.2,4.1,.1),tab(2.25,4.225,4)],
 [rc(1.8,2.75,2.75,3.6,.12),*rod(-1.5,.75),*rod(.2,.75),*rod(1.9,.75),rc(-2.5,1.625,-2,1.75),rc(.4,1.625,.9,1.75),rc(2.4,1.625,2.9,1.75),rc(1.5,2.1,1.625,2.5),rc(1.5,3.3,1.625,3.7),ci(-2.7,1,SC),ci(1.05,1.15,SC),ci(2.85,1.1,SC)],why='Side and cab in one piece. Slots take the deck, cab wall and roof')
ply('loco_deck','Locomotive deck','xy',1.625,[rc(-1.3,-2.95,1.3,3.1)]+[rc(-1.425,a,1.425,b) for a,b in((-2.5,-2),(.4,.9),(2.4,2.9))],[ci(0,-1.9,SC),ci(0,.6,SC),ci(0,2.3,SC)],why='Tabs lock into both sides. The boiler screws on from below')
ply('loco_wall','Cab front wall','xz',-1.625,[rc(-1.3,1.625+T,1.3,4.1),rc(-1.425,2.1,1.425,2.5),rc(-1.425,3.3,1.425,3.7)],[ci(.5,3.62,.45),ci(-.5,3.62,.45)],why='Two round windows look out over the boiler')
ply('loco_roof','Cab roof','xy',4.1,[rc(-1.75,.95,1.75,3.55,.2)],[rc(s*1.3625-.0625,a,s*1.3625+.0625,b) for s in(1,-1) for a,b in((2.05,2.45),)],color=BLUE,why='Drops over the tabs on the cab sides')
part('loco_boiler','Boiler',pr(BLUE),'''  // A round boiler with a flat foot, printed standing on its back end
  sketch end on xz(-1.45 inch) { round_end = circle(d: 1.6 inch, center: [0, 2.45 inch]) }
  barrel = extrude(end, 4.1 inch)
  nose = fillet(edges(barrel.end, barrel.sides), 0.16 inch)
  // Raised bands, like the straps on a real boiler
  sketch band_plan on xz(-1.1 inch) { band = circle(d: 1.68 inch, center: [0, 2.45 inch]) }
  band_back = extrude(band_plan, 0.14 inch)
  band_back_edge = chamfer(edges(band_back.start, band_back.sides), 0.038 inch)
  sketch band_plan_2 on xz(0.9 inch) { band = circle(d: 1.68 inch, center: [0, 2.45 inch]) }
  band_front = extrude(band_plan_2, 0.14 inch)
  band_front_edge = chamfer(edges(band_front.start, band_front.sides), 0.038 inch)
  // The headlamp
  sketch lamp_plan on xz(2.6 inch) { lamp = circle(d: 0.7 inch, center: [0, 2.45 inch]) }
  lamp = extrude(lamp_plan, 0.2 inch)
  lamp_edge = fillet(edges(lamp.end, lamp.sides), 0.08 inch)
  foot = cut(below: xy(1.75 inch))
  // Chimney and dome plug in here
  sketch plug_plan on xy(3.4 inch) {
    holes = circle(d: 0.41 inch, center: [0, -1.9 inch]) + circle(d: 0.41 inch, center: [0, -0.2 inch])
    // why: flat tops, so the holes print without supports
    roofs = '''+tear(0,-1.9,.41,0,-1)+' + '+tear(0,-.2,.41,0,-1)+'''
    plugs = holes + roofs
  }
  plugs = cut(plug_plan, depth: 0.55 inch)
  mounts = hole(xy(1.75 inch), at: [[0, -1.9 inch], [0, 0.6 inch]], d: 2.6 mm)'''.replace('mounts = hole(xy(1.75 inch), at: [[0, -1.9 inch], [0, 0.6 inch]], d: 2.6 mm)','''sketch mount_plan on xy(2.2 inch) { mounts = circle(d: 2.6 mm, center: [0, -1.9 inch]) + circle(d: 2.6 mm, center: [0, 0.6 inch]) }
  mounts = cut(mount_plan, depth: 0.5 inch)'''),(SEAT,bed((0,1.45,2.45),(0,1,0),(1,0,0))))
def turned(f,title,color,pts,c=0,head=None,frames=(SEAT,)):
    part(f,title,head or pr(color),'''  // Half the shape, spun round
  sketch half on xz { section = %s }
  body = revolve(half, axis: y)'''%poly(pts,c),frames)
turned('loco_chimney','Chimney',CREAM,[(0,-.35),(.19,-.35),(.211,-.3),(.211,.01),(.3,.01),(.24,.15),(.24,.55),(.46,.95),(.46,1.08),(.34,1.08),(.2,.75),(0,.55)],head=tpu(CREAM),frames=(SEAT,bed((0,0,1.08),(0,0,1),(1,0,0))))
part('loco_dome','Steam dome',tpu(CREAM),'''  // Half the shape, spun round. Its flat top lies on the printer bed, so it needs no supports
  sketch half on xz { section = path([0, -0.35 inch], line([0.19 inch, -0.35 inch]), line([0.211 inch, -0.3 inch]), line([0.211 inch, 0.01 inch]), line([0.36 inch, 0.01 inch]), line([0.33 inch, 0.2 inch]), arc([0.24 inch, 0.42 inch], through: [0.304 inch, 0.325 inch]), line([0, 0.42 inch])) }
  body = revolve(half, axis: y)''',(SEAT,bed((0,0,.42),(0,0,1),(1,0,0))))
part('loco_catcher','Cowcatcher',pr(BLUE),'''  // A sloped plow with slats, and a tongue that the side screws hold
  // why: the tongue slopes at 45 degrees underneath, so it prints without supports
  sketch side on yz(-1.35 inch) { wedge = %s }
  plow = extrude(side, 2.7 inch)
  sketch corner_cut on xy(2 inch) { left_corner = polygon([[-1.6 inch, -4 inch], [-0.6 inch, -4 inch], [-1.35 inch, -3.1 inch], [-1.6 inch, -3.1 inch]])
    right_corner = polygon([[1.6 inch, -4 inch], [0.6 inch, -4 inch], [1.35 inch, -3.1 inch], [1.6 inch, -3.1 inch]]) }
  corners = cut(corner_cut)
  sketch slat_plan on xz(2.98 inch) { slats = repeat(rect(0.12 inch, 0.75 inch, center: [0, 0.62 inch], corner: 0.05 inch), at: [[-0.6 inch, 0], [-0.3 inch, 0], [0, 0], [0.3 inch, 0], [0.6 inch, 0]]) }
  slats = cut(slat_plan, depth: -0.1 inch)
  sketch tongue_plan on yz(-1.3 inch) { tongue = %s }
  tongue = extrude(tongue_plan, 2.6 inch)
  bore = hole(tongue.end, at: [-2.7 inch, 1 inch], d: 2.6 mm)'''.replace('''  sketch slat_plan on xz(2.98 inch) { slats = repeat(rect(0.12 inch, 0.75 inch, center: [0, 0.62 inch], corner: 0.05 inch), at: [[-0.6 inch, 0], [-0.3 inch, 0], [0, 0], [0.3 inch, 0], [0.6 inch, 0]]) }
  slats = cut(slat_plan, depth: -0.1 inch)
''','''  sketch slat_plan on xz(4 inch) { slats = repeat(rect(0.12 inch, 0.8 inch, center: [0, 0.62 inch], corner: 0.05 inch), at: [[-0.45 inch, 0], [-0.15 inch, 0], [0.15 inch, 0], [0.45 inch, 0]]) }
  slats = cut(slat_plan, depth: 0.8 inch)
''')%(poly([(-3.02,.2),(-3.9,.2),(-3.9,.3),(-3.25,1.4),(-3.02,1.4)]),poly([(-3.1,.3),(-3.02,.28),(-2.5,.8),(-2.5,1.2),(-3.1,1.2)])),(SEAT,bed((0,-3.4,.2),(0,0,-1),(1,0,0))))
rod_wheel('loco_wheel','Driving wheel',1.5,HUBL,CREAM,5,pin=.42)
part('rod_sleeve','Rod sleeve',pr(BLUE),'''  // why: a tight screw clamps this sleeve to the wheel. The sleeve is longer than the wood is thick, so the bar always turns
  sketch half on xy { section = %s }
  sleeve = revolve(half, axis: x)'''%poly([(0,.067),(T+.115,.067),(T+.115,.19),(T+.04,.19),(T+.04,.12),(0,.12)]),(HUB,'  frame print_bed = place(origin: ['+I(T+.115)+', 0, 0], z: [1, 0, 0], x: [0, 1, 0])'))
ply('side_rod','Side rod','yz',0,[slot((0,0),(3.4,0),.44)],[ci(0,0,.27),ci(1.7,0,.27),ci(3.4,0,.27)],color=BLUE,why='Joins the three crank screws on one side',frames=(HUB,))
k.sides('loco_side',1.3,1.3+T);k.fix('deck','loco_deck');k.fix('cab_wall','loco_wall');k.fix('roof','loco_roof');k.fix('boiler','loco_boiler',at=up());k.fix('cowcatcher','loco_catcher')
k.fix('chimney','loco_chimney',at=(0,-1.9,3.25+E));k.fix('dome','loco_dome',at=(0,-.2,3.25+E))
r=None
for i,y in enumerate((-1.5,.2,1.9)):
    a='axle_%d'%(i+1); t=k.axle(a,y,.75,lead=(r,1) if r else None); r=r or t
    k.wheels(a,'loco_wheel',twist=(0,1,0))
for sd,rt,at in (('right',-1,-90),('left',1,0)):
    k.use('rod_'+sd,'side_rod')
    k.j.append('  joint rod_%s_turn = revolute(axle_1_%s.pin, rod_%s.hub, same_way: true, follows: axle_1_turn, ratio: %d, at: %d deg)'%(sd,sd,sd,rt,at))
    for i in(1,2,3):
        k.n+=1;k.fix('screw_%d'%k.n,'m3_screw',parent='axle_%d_%s.pin'%(i,sd),off=pl((0,0,1),(1,0,0),(0,0,T+.095)));k.fix('sleeve_%s_%d'%(sd,i),'rod_sleeve',fr='hub',parent='axle_%d_%s.pin'%(i,sd),off=pl((0,0,1),(1,0,0),(0,0,-.02)));k.fit.append('  fit thread_%d = threaded(screw_%d, axle_%d_%s)'%(k.n,k.n,i,sd))
for y,z,nm in((1.05,1.15,'standoff_1'),(2.85,1.1,'standoff_2')): k.spacer(nm,y,z,1.3,1.425)
for s in(1,-1): k.screw((s*(1.3+T),-2.7,1),(s,0,0),'cowcatcher')
for y in(-1.9,.6): k.screw((0,y,1.625),(0,0,-1),'boiler',.4)
k.doll('engineer',0,2.3,1.625+T)
capfile('locomotive',BLUE)
for s_,o_ in((1,'right'),(-1,'left')): k.cap('side_'+o_,(s_*(1.3+T/2),2.25,4.1+T))
k.grip('chimney','boiler',.15);k.grip('dome','boiler',.15)
k.write()
# ================= 4 helicopter
k=Kit('helicopter','Gear helicopter',(0,.8,-.1))  # why: the wheels reach 0.1 in below the drawing's zero
ply('heli_side','Helicopter side','yz',0,[poly([(-2.95,1.1),(-2.1,.48),(1.3,.48),(2.3,1.5),(2.3,2.6),(1.6,3.1),(-1.2,3.1),(-2.95,1.9)],.3)],
 [*rod(-1.7,.75),*rod(.6,.75),rc(-.05,1.45,.3,1.575),rc(.9,1.45,1.25,1.575),rc(-.7,2.75,-.3,2.875),rc(.8,2.75,1.2,2.875),ci(-2.45,1.4,SC),ci(1.9,2.15,SC),ci(-.6,1.05,SC),poly([(-2.2,1.85),(-1.05,2.6),(-.2,2.6),(-.2,1.75),(-2.2,1.75)],.045),rc(.0,1.75,1.3,2.55,.2)],why='Big windows let you watch the gears')
ply('heli_low','Lower gear plate','xy',1.45,[rc(-.75,-.15,.75,1.35),rc(-.875,-.05,.875,.3),rc(-.875,.9,.875,1.25)],[ci(0,.6,AX)],why='Holds the bottom of the rotor shaft')
ply('heli_top','Upper deck','xy',2.75,[rc(-.75,-1,.75,1.6),rc(-.875,-.7,.875,-.3),rc(-.875,.8,.875,1.2)],[ci(0,.6,AX),rc(-.0625,1.0,.0625,1.4)],why='Holds the top of the rotor shaft. The tail boom locks into the small slot')
solid('heli_nose','Helicopter nose',PURPLE,.74,[(-1.92,.62),(-2.6,.75),(-3.25,1.25),(-3.3,1.65),(-2.9,2.1),(-2.25,2.35),(-1.92,2.35)],.18,'''  mount = hole(body.end, at: [-2.45 inch, 1.4 inch], d: 2.6 mm)''',down=6)
part('bevel_gear','Bevel gear',pr(PURPLE),'''  // Two of these mesh at a right angle. The points of both cones meet at the axle
  sketch small on yz(0.32 inch) { teeth = gear(16, module: 0.04 inch, cone: 45 deg, backlash: 0.008 inch) }
  sketch large on yz(0.5 inch) { teeth = gear(16, module: 0.0625 inch, cone: 45 deg, backlash: 0.0125 inch) }
  gear = loft([small, large])
  sketch hub_plan on yz(0.45 inch) { boss = circle(d: 0.5 inch) }
  hub_boss = extrude(hub_plan, 0.2 inch)
  sketch bore_plan on yz { bore = circle(d: 0.13 inch) }
  bore = cut(bore_plan)
'''+GRIP3%('0.34 inch','0.29 inch'),(HUB,))
_g=files['bevel_gear.part'].replace('part "Bevel gear"','part "Axle gear"').replace('''  sketch hub_plan on yz(0.45 inch) { boss = circle(d: 0.5 inch) }
  hub_boss = extrude(hub_plan, 0.2 inch)''','''  // why: this sleeve fills the space between the two tubes, so the gear can't slide out of mesh
  sketch hub_plan on yz(-0.492 inch) { boss = circle(d: 0.36 inch) }
  hub_boss = extrude(hub_plan, 0.9 inch)''').replace(I(.29)+')',I(.14)+')')
assert _g.count('why: this sleeve')==1
_g=_g.replace('  frame hub','''  // The end of the tube sits in this shallow cone
  sketch seat_plan on xy { seat_ring = polygon([[0.51 inch, 0], [0.51 inch, 0.107 inch], [0.468 inch, 0.065 inch], [0.468 inch, 0]]) }
  seat_ring = cut(seat_plan, axis: x)
  frame hub''',1)
files['heli_drive_gear.part']=_g
rod_wheel('heli_rim','Helicopter rim',1.4,.4,CREAM,5,groove=.05)
tyre('heli_tire','Helicopter TPU tire',1.7,1.4,.4,20)
part('heli_rotor_hub','Rotor hub',pr(CREAM),'''  // A tall hub that hides the shaft and turns on the upper deck. The rotor screws on top
  sketch half on xy {
    section = %s
  }
  hub_body = revolve(half, axis: x)
  sketch plan on yz(-0.4 inch) { screw_bar = rect(0.34 inch, 1.06 inch, corner: 0.06 inch)
    shaft_room = circle(d: 0.3 inch)
    outline = screw_bar - shaft_room }
  bar = extrude(plan, 0.4 inch)
  sketch mount_plan on yz(0.01 inch) { mounts = circle(d: 2.6 mm, center: [0.28 inch, 0]) + circle(d: 2.6 mm, center: [-0.28 inch, 0]) }
  mounts = cut(mount_plan, depth: 0.38 inch)
  // why: a side screw bites the shaft, so the rotor stays on with no glue
  sketch lock_plan on xy(0.6 inch) { lock = circle(d: 2.6 mm, center: [-0.22 inch, 0]) }
  lock = cut(lock_plan, depth: 0.56 inch)'''%poly([(-2.173,.0886),(-1.66,.0886),(-1.66,.063),(-.036,.063),(-.036,0),(0,0),(0,.425),(-.38,.425),(-.8,.22),(-2.173,.2)]),(HUB,))
ply('heli_rotor','Main rotor','yz',0,['spin(%s, count: 4)'%slot((0,0),(2.7,0),.65,.45),ci(0,0,1.1),'(%s - %s)'%(ci(0,0,5.62),ci(0,0,5.18))],[ci(.28,0,SC),ci(-.28,0,SC)],color=PURPLE,why='Four flat blades with a ring round them, all one piece, so no blade end can poke',frames=(HUB,))
part('heli_tail_block','Tail clamp',pr(CREAM),'''  // Sits between the sides and grips the tail boom
  sketch side on yz(-0.75 inch) { block = '''+poly([(1.55,1.875),(2.15,1.875),(2.2,1.925),(2.2,2.5),(2.05,2.7),(1.55,2.7),(1.5,2.65),(1.5,1.925)])+''' }
  block = extrude(side, 1.5 inch)
  sketch groove_plan on xy(3 inch) { groove = rect('''+I(T+.005)+''', 1.8 inch, center: [0, 2.2 inch]) }
  groove = cut(groove_plan)
  mounts = hole(block.end, at: [1.9 inch, 2.15 inch], d: 2.6 mm)'''.replace('''  groove = cut(groove_plan)''','''  groove = cut(groove_plan, depth: 0.95 inch)'''))
ply('heli_boom','Tail boom','yz',-T/2,[poly([(.95,2.06),(2.4,2.06),(4.6,2.45),(5,3.6),(4.5,3.6),(4.12,3.12),(1.72,3.12),(1.72,2.75),(.95,2.75)],[.08,.08,.08,.08,.08,.08,.12,.04,0]),tab(1.2,2.875,2.7)],[ci(4.55,2.95,SC)],color=PURPLE,why='Boom and fin in one piece, over 1 in deep where it leaves the clamp, so a push on the tail bends it less. A tab locks it up into the deck')
part('heli_tail_rotor','Tail rotor',pr(CREAM),'''  // Spins loose on a screw
  sketch plan on yz { blades = spin(slot(from: [0, 0], to: [0.38 inch, 0], width: 0.2 inch, end_width: 0.26 inch), count: 3)
    middle = circle(d: 0.5 inch)
    bore = circle(d: 0.315 inch)
    outline = blades + middle - bore }
  rotor = extrude(plan, 0.12 inch)''',(HUB,))
part('heli_guard','Gear guard',pr(CREAM),'''  // why: a box round the gears, so no finger, hair or string gets in. It goes up from below, snaps onto the axle tubes, and two screws hold it
  sketch outer_plan on xy(0.06 inch) { outer = rect(1.48 inch, 1.4 inch, center: [0, 0.6 inch], corner: 0.05 inch) }
  box = extrude(outer_plan, 1.37 inch)
  sketch inner_plan on xy(2 inch) { inner = rect(1.32 inch, 1.24 inch, center: [0, 0.6 inch]) }
  room = cut(above: xy(3 inch))
  // Two arms reach forward to the screws. 45 degrees underneath, so they need no supports
  sketch arm_plan on yz { arm = %s }
  arms_right = extrude(arm_plan, 0.42 inch, from: 0.32 inch)
  arms_left = extrude(arm_plan, 0.42 inch, from: 0.32 inch, down: true)
  mounts = hole(arms_right.end, at: [-0.6 inch, 1.05 inch], d: 2.6 mm)
  // The axle tubes snap into these slots. The two bumps keep the guard up
  sketch slot_plan on yz {
    seat_hole = circle(d: 0.176 inch, center: [0.6 inch, 0.745 inch])
    way_in = %s
    right_bump = circle(d: 0.06 inch, center: [0.705 inch, 0.86 inch])
    left_bump = circle(d: 0.06 inch, center: [0.495 inch, 0.86 inch])
    axle_slot = seat_hole + way_in - right_bump - left_bump
  }
  axle_slot = cut(slot_plan)
  // why: windows 4 mm wide show the gears, and are too narrow for a finger
  sketch window_plan on xz(0.2 inch) { front_windows = %s }
  front_windows = cut(window_plan, depth: 0.3 inch)
  sketch back_window_plan on xz(-1.1 inch) { back_windows = %s }
  back_windows = cut(back_window_plan, depth: 0.3 inch)'''.replace("  room = cut(above: xy(3 inch))","  room = cut(inner_plan, depth: 1.86 inch)")%(poly([(-.09,.24),(-.76,.91),(-.76,1.14),(-.69,1.21),(-.09,1.21)]),rc_(.512,.745,.688,1.6),rep('rect(4 mm, 0.9 inch, center: [0, 0.78 inch])',[(-.2,0),(0,0),(.2,0)]),rep('rect(4 mm, 0.9 inch, center: [0, 0.78 inch])',[(x,0) for x in(-.5,-.3,-.1,.1,.3,.5)])),(SEAT,bed((0,.6,.06),(0,0,-1),(1,0,0))))
k.sides('heli_side',.75,.75+T)
for a in('low','top'): k.fix('gear_plate_'+a,'heli_'+a)
k.fix('nose','heli_nose');k.fix('tail_clamp','heli_tail_block');k.fix('tail_boom','heli_boom')
r=k.axle('main_axle',.6,.75,middle=True);k.wheels('main_axle','heli_rim',tyre='heli_tire')
k.fix('drive_gear','heli_drive_gear',fr='hub',parent='main_axle.hub')
k.axle('front_axle',-1.7,.75,lead=(r,1));k.wheels('front_axle','heli_rim',tyre='heli_tire')
SZ=3.039;HZT=5.06+E
k.axle('rotor_shaft',0,0,lead=(r,-1),at=(0,.6,SZ),zd=(0,0,1),xd=(1,0,0),tubes=(48.4*MM-SZ,73.4*MM-SZ))
h=math.radians(11.25)
k.fix('shaft_gear','bevel_gear',fr='hub',parent='rotor_shaft.hub',off=pl((0,0,1),(math.cos(h),math.sin(h),0),(0,0,.75-SZ)))
k.fix('rotor_hub','heli_rotor_hub',fr='hub',parent='rotor_shaft.hub',off=pl((0,0,1),(1,0,0),(0,0,HZT-SZ)))
k.fix('rotor','heli_rotor',fr='hub',parent='rotor_hub.hub')
for s in(1,-1):
    k.n+=1;k.fix('screw_%d'%k.n,'m3_screw',parent='rotor_hub.hub',off=pl((0,0,1),(1,0,0),(s*.28,0,T)));k.fit.append('  fit thread_%d = threaded(screw_%d, rotor_hub)'%(k.n,k.n))
k.use('tail_rotor','heli_tail_rotor');k.frame('tail_rotor_spot',(.0275+T/2,4.55,2.95),(1,0,0),(0,1,0));k.j.append('  joint tail_rotor_turn = revolute(tail_rotor_spot, tail_rotor.hub, same_way: true, limit: -720..720 deg)')
k.pin('tail_pin',.16,.21,None,((1,0,0),(0,1,0),(T/2,4.55,2.95)),((-1,0,0),(0,1,0),(-T/2,4.55,2.95)))
k.n+=1;k.fix('screw_%d'%k.n,'m3_screw',parent='rotor_hub.hub',off=pl((0,1,0),(1,0,0),(0,.53,-.22)));k.fit.append('  fit thread_%d = threaded(screw_%d, rotor_hub)'%(k.n,k.n));k.grip('rotor_shaft','screw_%d'%k.n,.3)
k.grip('main_axle','drive_gear',.1);k.grip('rotor_shaft','shaft_gear',.1)
capfile('helicopter',PURPLE);k.cap('tail_boom',(0,1.2,2.75+T))
for s in(1,-1):
    k.screw((s*(.75+T),-2.45,1.4),(s,0,0),'nose');k.screw((s*(.75+T),1.9,2.15),(s,0,0),'tail_clamp')
k.fix('gear_guard','heli_guard')
for s in(1,-1): k.screw((s*(.75+T),-.6,1.05),(s,0,0),'gear_guard')
k.write()
# ================= 5 night bus
k=Kit('night_bus','Light-up night bus',(0,-.4,0))
CW,CD,CH=26.6*MM,20.5*MM,14.5*MM; CS=CD+.052   # a 5-hole lever clip: width, depth, height. CS: where its strap's feet go
wy=[-2.75+1.12*i for i in range(5)]
def fuse_slots(x,y): return [rc(x-.135,y+s*.315-.045,x+.135,y+s*.315+.045) for s in(1,-1)]
ply('bus_side','Bus side','yz',0,[rc(-3.4,.55,3.4,3.3,.15),tab(0,3.425,3.2)]+[rc(y-.4,.38,y+.4,1.0,.15) for y in(-2.1,2.1)],[rc(y,2.0,y+.9,2.9,.14) for y in wy]+[*rod(-2.1,.65),*rod(2.1,.65),rc(-1.2,1.15,-.7,1.275),rc(.7,1.15,1.2,1.275),rc(-3.275,1.45,-3.15,1.85),rc(3.15,1.45,3.275,1.85),ci(-1.6,.8,SC),ci(1.6,.8,SC),ci(0,2.45,SC) if 0 else ci(-.0,1.6,SC)],color=YEL,why='Five windows a side. Slots take the floor, ends and roof')
ply('bus_floor','Bus floor','xy',1.15,[rc(-1.2,-3.1,1.2,3.1),rc(-1.325,-1.2,1.325,-.7),rc(-1.325,.7,1.325,1.2)],[rep('circle(d: 0.134 inch)',[(.5,-2.2),(-.45,-1.35)])]+[rc(s*.745-.045,1.49,s*.745+.045,1.91) for s in(1,-1)]+[rc(s*CS-.045,-.345,s*CS+.045,-.095) for s in(1,-1)]+fuse_slots(.82,-1.25),why='The battery box and the wire clips sit on this')
ply('bus_roof','Bus roof','xy',3.3,[rc(-1.45,-3.5,1.45,3.5,.3)],[rc(s*1.2625-.0625,a,s*1.2625+.0625,b) for s in(1,-1) for a,b in((-.2,.2),)],why='Pull two soft caps and it lifts off, so the dolls can ride')
ply('bus_front','Bus front wall','xz',3.15,[rc(-1.2,.6,1.2,3.3),rc(-1.325,1.45,1.325,1.85)],[rc(-.95,2.1,.95,3,.14),ci(.75,1.0,SC),ci(-.75,1.0,SC),ci(0,1.44,.3)],color=YEL,why='Windshield, and a hole above the floor for the headlamp wires')
ply('bus_back','Bus back wall','xz',-3.275,[rc(-1.2,.6,1.2,3.3),rc(-1.325,1.45,1.325,1.85)],[rc(-.8,1.375,.8,3,.14),ci(1.0,2.2,.205),ci(-1.0,2.2,.205)],color=YEL,why='The battery box slides in through the back door. The low sill keeps it from sliding out')
solid('bus_hood','Bus hood',YEL,1.05,[(-3.28,.62),(-4.3,.62),(-4.36,1.3),(-4.1,1.75),(-3.28,1.92)],.12,'''  // Hollow, to leave room for the lamps and their wires. The far end slopes in at 45 degrees, so it prints without supports
  sketch hollow_plan on xz(3.66 inch) { hollow = rect(1.8 inch, 0.85 inch, center: [0, 1.17 inch], corner: 0.1 inch)
    ears = circle(d: 0.36 inch, center: [0.75 inch, 1 inch]) + circle(d: 0.36 inch, center: [-0.75 inch, 1 inch])
    outline = hollow - ears }
  hollow = extrude(hollow_plan, 0.01 inch)'''.replace('hollow = extrude(hollow_plan, 0.01 inch)','''hollow = cut(hollow_plan, depth: 0.42 inch)
  sketch slope_plan on yz(0.9 inch) { slope = polygon([[-3.65 inch, 0.745 inch], [-3.66 inch, 0.745 inch], [-4.075 inch, 1.16 inch], [-4.075 inch, 1.18 inch], [-3.66 inch, 1.595 inch], [-3.65 inch, 1.595 inch]]) }
  slope = cut(slope_plan, depth: 1.8 inch)''')+'''
  // Flat round bezels with holes for the headlamps
  sketch bezel_plan on xz(4.1 inch) { bezels = circle(d: 0.5 inch, center: [0.68 inch, 1.32 inch]) + circle(d: 0.5 inch, center: [-0.68 inch, 1.32 inch]) }
  bezels = extrude(bezel_plan, 0.3 inch)
  sketch lamp_plan on xz(4.6 inch) { lamps = circle(d: 0.205 inch, center: [0.68 inch, 1.32 inch]) + circle(d: 0.205 inch, center: [-0.68 inch, 1.32 inch]) }
  lamps = cut(lamp_plan, depth: 0.6 inch)
  // The lamp's rim seats in this pocket, and a soft ring outside holds it
  sketch pocket_plan on xz(4.28 inch) { pockets = circle(d: 0.26 inch, center: [0.68 inch, 1.32 inch]) + circle(d: 0.26 inch, center: [-0.68 inch, 1.32 inch]) }
  pockets = cut(pocket_plan, depth: 0.55 inch)
  // A smiling grille
  sketch smile_plan on xz(4.6 inch) { smile = stroke([-0.42 inch, 1 inch], arc([0.42 inch, 1 inch], through: [0, 0.8 inch]), width: 0.09 inch) }
  smile = cut(smile_plan, depth: 0.33 inch)
  mounts = hole(xz(3.28 inch), at: [[0.75 inch, 1 inch], [-0.75 inch, 1 inch]], d: 2.6 mm)'''.replace('''  mounts = hole(xz(3.28 inch), at: [[0.75 inch, 1 inch], [-0.75 inch, 1 inch]], d: 2.6 mm)''','''  sketch mount_plan on xz(3.635 inch) { mounts = circle(d: 2.6 mm, center: [0.75 inch, 1 inch]) + circle(d: 2.6 mm, center: [-0.75 inch, 1 inch]) }
  mounts = cut(mount_plan, depth: 0.5 inch)'''),fil=.06,down=4)
rod_wheel('bus_wheel','Bus wheel',1.3,.3,YEL,5)
part('lamp_ring','Lamp ring',tpu(CREAM),'''  // why: pushes over the LED from outside and holds it, so it needs no glue
  sketch end on yz { ring = circle(d: 0.38 inch)
    bore = circle(d: 0.19 inch)
    outline = ring - bore }
  ring = extrude(end, 0.09 inch)''',(HUB,))
def strap(f,title,why,a,top,wide,color):
    # an arch of soft TPU: a is half the inside width, top the inside height
    foot=lambda s:poly([(s*x,y) for x,y in((a,.1),(a,-T-.125),(a+.045,-T-.125),(a+.13,-T-.035),(a+.13,-T-.005),(a+.07,-T-.005),(a+.07,.1))])
    part(f,title,tpu(color),'''  // why: %s
  sketch arch on xz(%s) {
    outside = %s
    inside = %s
    right_foot = %s
    left_foot = %s
    outline = outside - inside + right_foot + left_foot
  }
  strap = extrude(arch, %s)'''%(why,I(-wide/2),rc(-a-.075,0,a+.075,top+.075,.08),rc(-a,-.2,a,top),foot(1),foot(-1),I(wide)),(SEAT,'  // Printed on its side, so it needs no supports and bends along its layers\n  frame print_bed = '+pl((0,1,0),(1,0,0),(0,wide/2,.3))))
strap('battery_strap','Battery strap','arches over the battery box and snaps into two slots. The box slides out under it, so nothing comes apart to change the batteries',.705,.735,.4,YEL)
strap('clip_strap','Clip strap','holds both wire clips down with no glue or tape. It lies on the middle lever of each clip and keeps it shut, so the battery wires stay where staff put them',CD+.007,.56,.23,YEL)
strap('fuse_strap','Fuse strap','holds the fuse joint down',.27,.32,.25,YEL)
part('fuse_link','Fuse joint',['mass 3 g','color "#c3c8cc"','bought','designation "2-wire lever connector and a 0.5 A resettable fuse (PTC), fitted by staff"'],'''  // why: if two wires ever touch, this fuse gets warm and cuts the current. It works again after a rest
  // rough: the joint, the round fuse and its two sleeved legs
  sketch plan on xy { joint = rect(18.6 mm, 13.2 mm, corner: 0.03 inch) }
  joint = extrude(plan, 8.4 mm)
  sketch leg_plan on yz(-0.85 inch) { legs = circle(d: 2 mm, center: [0, 0.16 inch]) }
  legs = extrude(leg_plan, 0.6 inch)
  sketch fuse_plan on xy(0.1 inch) { fuse = circle(d: 7.4 mm, center: [-0.62 inch, 0]) }
  fuse = extrude(fuse_plan, 3.1 mm)
  color fuse "#f0b429"''')
def fuse(k,x,y,z):
    k.fix('fuse','fuse_link',at=(x,y,z));k.fix('fuse_strap','fuse_strap',at=(x,y,z),x=(0,1,0));k.fit.append('  fit hold_fuse = pinched(fuse, fuse_strap, by: 0.35 mm)')
part('wire_clip','Wire clip',['mass 7 g','color "#c3c8cc"','bought','designation "5-hole lever connector, 28 to 12 AWG, 26.6 x 20.5 x 14.5 mm"'],'''  // rough: the wires go in at the front, toward -Y. Each orange lever locks one wire
  sketch plan on xy { outline = rect(26.6 mm, 20.5 mm, corner: 0.03 inch) }
  body = extrude(plan, 13.5 mm)
  sketch hole_plan on xz(10.3 mm) { holes = repeat(rect(3.4 mm, 3.4 mm, center: [0, 5 mm]), at: row(from: [-10 mm, 0], to: [10 mm, 0], count: 5)) }
  holes = cut(hole_plan, depth: 9 mm)
  sketch lever_plan on xy(13.4 mm) { levers = repeat(rect(4 mm, 13 mm, center: [0, 2 mm]), at: row(from: [-10 mm, 0], to: [10 mm, 0], count: 5)) }
  levers = extrude(lever_plan, 1.1 mm)
  color levers.end "#f08a24"''')
def clips(k,at,x,**kw):
    # two clips back to back under one strap. x is the direction the strap runs
    y=(-x[1],x[0],0)
    for s,nm in((1,'red'),(-1,'black')):
        o=tuple(at[q]+x[q]*s*CD/2 for q in range(3))
        k.fix('clip_'+nm,'wire_clip',at=o,x=tuple(s*v for v in y))
    k.fix('clip_strap','clip_strap',at=at,x=x)
    for nm in('red','black'): k.fit.append('  fit hold_%s = pinched(clip_%s, clip_strap, by: 0.35 mm)'%(nm,nm))
part('stop_sign','Stop sign',pr('#d8362a'),'''  // Swings out from the side on one screw
  sketch arm_plan on yz(0.01 inch) { bar = slot(from: [0, 0], to: [-0.8 inch, 0], width: 0.34 inch)
    plate = move(turn(ngon(8, across: 0.75 inch), 22.5 deg), by: [-0.85 inch, 0])
    eye = circle(d: 0.5 inch)
    bore = circle(d: 0.315 inch)
    outline = bar + plate + eye - bore }
  sign = extrude(arm_plan, 0.1 inch)'''.replace('turn(ngon(8, across: 0.75 inch), 22.5 deg)','ngon(8, across: 0.75 inch)'),(HUB,))
k.sides('bus_side',1.2,1.2+T)
for a in('floor','roof'): k.fix(a,'bus_'+a)
k.fix('front_wall','bus_front');k.fix('back_wall','bus_back');k.fix('hood','bus_hood',at=(0,-E,0) if E else None)
r=k.axle('rear_axle',2.1,.65);k.wheels('rear_axle','bus_wheel');k.axle('front_axle',-2.1,.65,lead=(r,1));k.wheels('front_axle','bus_wheel')
k.fix('batteries','battery_box',at=(0,1.7,1.15+T));clips(k,(0,-.22,1.15+T),(1,0,0))
for s,nm in((1,'right'),(-1,'left')):
    k.fix('headlamp_'+nm,'led_white',at=(s*.68,-4.44-E,1.32),z=(0,-1,0),x=(1,0,0),fr='hub');k.fix('tail_lamp_'+nm,'led_red',at=(s*1.0,3.31-E,2.2),z=(0,1,0),x=(1,0,0),fr='hub')
    k.fix('headlamp_ring_'+nm,'lamp_ring',at=(s*.68,-4.4-E,1.32),z=(0,-1,0),x=(1,0,0),fr='hub');k.fix('tail_lamp_ring_'+nm,'lamp_ring',at=(s*1.0,3.275,2.2),z=(0,1,0),x=(1,0,0),fr='hub');k.grip('headlamp_'+nm,'headlamp_ring_'+nm,.2);k.grip('tail_lamp_'+nm,'tail_lamp_ring_'+nm,.2)
    k.screw((s*.75,-3.15,1),(0,1,0),'hood',.5)
k.doll('driver',.5,-2.2,1.15+T);k.doll('rider',-.45,-1.35,1.15+T)
k.fix('battery_strap','battery_strap',at=(0,1.7,1.15+T));k.fit.append('  fit hold_batteries = pinched(batteries, battery_strap, by: 0.45 mm)')
capfile('night_bus',YEL)
for s_,o_ in((1,'right'),(-1,'left')): k.cap('side_'+o_,(s_*(1.2+T/2),0,3.3+T))
for y,nm in((-1.6,'standoff_1'),(1.6,'standoff_2')): k.spacer(nm,y,.8,1.2,1.325)
k.use('stop_sign','stop_sign');k.frame('stop_sign_spot',(1.205+T,0,1.6),(1,0,0),(0,1,0));k.j.append('  joint stop_sign_turn = revolute(stop_sign_spot, stop_sign.hub, same_way: true, limit: 0..180 deg)')
k.pin('sign_pin',.13,.24,None,((1,0,0),(0,1,0),(1.2+T,0,1.6)),((-1,0,0),(0,1,0),(1.2,0,1.6)))
fuse(k,.82,-1.25,1.15+T)
k.write()
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kits2.py')).read())
