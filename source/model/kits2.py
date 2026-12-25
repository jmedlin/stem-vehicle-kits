import re
# ================= 6 dump truck
k=Kit('dump_truck','Syringe dump truck',(.7,0,0))
HY,HZ=2.7,1.5; PY_,PZ=-2.0,.66; EY,EZ=1.1,1.45
Lr=math.hypot(EY-PY_,EZ-PZ); ang=math.degrees(math.atan2(EZ-PZ,EY-PY_))
ply('dump_rail','Dump truck side rail','yz',0,[poly([(-3.2,.5),(2.7,.5),(2.7,1.72),(-1.0,1.72),(-1.42,1.65),(-3.2,1.65)],.06),ci(HY,HZ,.44),tab(-2.87,1.775,1.6),tab(-1.92,1.775,1.6),ci(PY_,PZ,.56)],
 [*rod(-2.6,.75),*rod(1.7,.75),ci(HY,HZ,SC),ci(PY_,PZ,.17),ci(-3.0,1.15,SC),ci(2.35,1.0,SC),slot((-.9,.9),(.45,1.05),.45),ci(EY,EZ,.3)],why='Holds both axles, the bed hinge and the syringe pivot. The driver reaches the cross screw through the round hole near the top')
ply('dump_cab_floor','Cab floor','xy',1.65,[rc(-1.1,-3.3,1.1,-1.45,.1)],[rc(s*.6625-.0625,a,s*.6625+.0625,b) for s in(1,-1) for a,b in((-3.07,-2.67),(-2.12,-1.72))]+[ci(.93,-2.4,SC),ci(-.93,-2.4,SC)],why='Drops over the tabs on the rails')
part('dump_cab','Dump truck cab',pr(ORG),'''  // The side view, made as wide as the truck
  // why: it prints standing on its roof, with every edge at 45 degrees or steeper, so it needs no supports
  sketch side on yz(-1.05 inch) { profile = %s }
  body = extrude(side, 2.1 inch)
  // The bottom edge stays square, so the walls stand flat on the floor
  soft = chamfer(edges(body.start + body.end, body.side(profile.edge[1]) + body.side(profile.edge[2]) + body.side(profile.edge[3]) + body.side(profile.edge[4]) + body.side(profile.edge[5])) + edges(body.side(profile.edge[2]), body.side(profile.edge[1]) + body.side(profile.edge[3])), 0.1 inch)
  hollow = shell(open: body.side(profile.edge[0]), wall: 0.09 inch)
  // Side windows, a windshield in two panes and a back window
  sketch side_window_plan on yz { window = %s }
  side_window = cut(side_window_plan)
  sketch front_window_plan on xz(3.5 inch) {
    right_pane = %s
    left_pane = %s
    panes = right_pane + left_pane
  }
  front_window = cut(front_window_plan, depth: 1 inch)
  // A friendly grille
  sketch grille_plan on xz(3.5 inch) { bars = repeat(rect(0.08 inch, 0.4 inch, center: [0, 2.14 inch]), at: row(from: [-0.5 inch, 0], to: [0.5 inch, 0], count: 6)) }
  grille = cut(grille_plan, depth: 0.5 inch)
  // Posts on the walls take two screws from below
  sketch post_plan on xz(2.25 inch) {
    right_post = %s
    left_post = %s
    posts = right_post + left_post
  }
  posts = extrude(post_plan, 0.3 inch)
  sketch mount_plan on xy(2.175 inch) { mounts = circle(d: 2.6 mm, center: [0.93 inch, -2.4 inch]) + circle(d: 2.6 mm, center: [-0.93 inch, -2.4 inch]) }
  mounts = cut(mount_plan, depth: 0.5 inch)'''%((poly([(-3.27,1.775),(-1.48,1.775),(-1.48,3.6),(-2.7,3.6),(-3.1,2.6),(-3.27,2.43)],[0,0,0,0,.1,.1]),poly([(-2.35,2.52),(-2.18,2.52),(-1.8,2.9),(-1.8,3.3),(-2.55,3.3),(-2.73,2.9)]))+tuple(poly([(s*x,z) for x,z in((.06,3.4),(.8,3.4),(.8,2.9),(.515,2.615),(.345,2.615),(.06,2.9))]) for s in(1,-1))+tuple(poly([(s*x,z) for x,z in((.98,1.775),(.77,1.775),(.77,2.275),(.98,2.485))]) for s in(1,-1))),(SEAT,bed((0,-2.1,3.6),(0,0,1),(1,0,0))))
hg='  frame hinge = '+pl((-1,0,0),(0,1,0),(0,HY,HZ))
ply('bed_floor','Bed floor','xy',1.75,[rc(-1.2,-.95,1.2,2.95)]+[tab(c,1.325,1.1,s) for c in(-.15,2.15) for s in(1,-1)],[rep('circle(d: 0.134 inch)',[(.35,2.34),(-.35,2.34),(0,1.5),(0,1.75)]),rc(-.8,-1,-.4,-.8),rc(.4,-1,.8,-.8)],color=ORG,why='Tabs lock into the bed sides',frames=(SEAT,hg))
ply('bed_side','Bed side','yz',0,[poly([(-1.05,1.62),(2.95,1.62),(3.1,2.75),(-1.05,3.0)],.12)],[rc(-.35,1.75,.05,1.875),rc(1.95,1.75,2.35,1.875),rc(-.925,2.2,-.8,2.6)],color=ORG,why='Slots take the floor and the front wall')
ply('bed_front','Bed front wall','xz',.8,[rc(-1.2,1.75+T,1.2,3.05),rc(-1.325,2.2,1.325,2.6),rc(-.8,1.75,-.4,1.775+T),rc(.4,1.75,.8,1.775+T)],color=ORG,why='Stops the load sliding into the cab')
part('bed_hinge','Bed hinge',pr(CREAM),'''  // Screws under the bed and turns on a dowel through the rails
  sketch side on yz(-0.56 inch) {
    knuckle = circle(d: 0.49 inch, center: [2.7 inch, 1.5 inch])
    pad = rect(0.76 inch, 0.36 inch, center: [2.53 inch, 1.57 inch])
    bore = circle(d: 0.315 inch, center: [2.7 inch, 1.5 inch])
    outline = knuckle + pad - bore
  }
  hinge = extrude(side, 1.12 inch)
  sketch mount_plan on xy(1.8 inch) { mounts = circle(d: 2.6 mm, center: [0.35 inch, 2.34 inch]) + circle(d: 2.6 mm, center: [-0.35 inch, 2.34 inch]) }
  mounts = cut(mount_plan)''',(SEAT,bed((.56,2.6,1.5),(1,0,0),(0,1,0))))
part('bed_eye','Bed eye',pr(CREAM),'''  // The plunger pushes here. Two ears hold the cross screw
  // why: the left ear is thicker and its hole stops short, so the end of the cross screw is covered
  sketch side on yz(-0.32 inch) {
    ear = circle(d: 0.32 inch, center: [1.1 inch, 1.45 inch])
    web = rect(0.41 inch, 0.3 inch, center: [1.145 inch, 1.6 inch])
    outline = ear + web
  }
  ears = extrude(side, 0.54 inch)
  bore = hole(ears.end, at: [1.1 inch, 1.45 inch], d: 2.6 mm, depth: 0.49 inch)
  // A deep block behind the ears takes two screws from the bed
  sketch block_plan on yz(-0.36 inch) { block = '''+octo(1.33,1.39,1.93,1.75,.04)+''' }
  block = extrude(block_plan, 0.72 inch)
  sketch gap_plan on xy(1.68 inch) { gap = rect(0.2 inch, 0.6 inch, center: [0, 1.02 inch]) }
  gap = cut(gap_plan, depth: 0.6 inch)
  sketch mount_plan on xy(1.8 inch) { mounts = circle(d: 2.6 mm, center: [0, 1.5 inch]) + circle(d: 2.6 mm, center: [0, 1.75 inch]) }
  mounts = cut(mount_plan)''',(SEAT,bed((0,1.6,1.75),(0,0,1),(1,0,0)),'  frame eye = '+pl((-1,0,0),(0,1,0),(0,EY,EZ))))
part('bed_pin','Bed hinge pin',pr(CREAM),'''  // why: a smooth printed pin on each side, held by the same M3 x 12 screw, so the hinge needs no rod
  sketch end on yz { pin = circle(d: 0.3 inch) }
  pin = extrude(end, 0.45 inch)
  bore = hole(pin.left, at: [0, 0], d: 2.6 mm, depth: 0.37 inch)''',(HUB,))
part('syringe_barrel','Syringe barrel',['material "Polypropylene" (density: 905 kg/m3)','color "#dbe7ec"','bought','designation "5 mL luer-slip syringe, no needle, 0.55 in barrel, 3-1/16 in long when shut"'],'''  // The barrel points along +Y. The slip tip is 4 mm wide at its end, and the hose pushes over it
  sketch half on xy {
    wall = %s
  }
  barrel = revolve(half, axis: y)
  // Finger wings
  sketch wing_plan on xz(-2.5 inch) {
    wing = slot(from: [-0.33 inch, 0], to: [0.33 inch, 0], width: 0.4 inch)
    bore = circle(d: 0.5 inch)
    outline = wing - bore
  }
  wings = extrude(wing_plan, 0.07 inch, down: true)'''%poly([(.04,-.15),(.079,-.15),(.0875,.2),(.275,.2),(.275,2.5),(.3,2.5),(.3,2.57),(.24,2.57),(.24,.26),(.04,.26)]),('  frame pivot = '+pl((-1,0,0),(0,1,0)),'  frame slide = '+pl((0,1,0),(1,0,0)),SEAT))
part('syringe_plunger','Syringe plunger',['material "Polypropylene" (density: 905 kg/m3)','color "#f4f7f8"','bought','designation "comes with the syringe"'],'''  // The rod with its rubber seal and thumb plate
  sketch half on xy {
    rod = %s
  }
  rod = revolve(half, axis: y)'''%poly([(0,.3),(.236,.3),(.236,.5),(.1,.5),(.1,2.84),(.28,2.84),(.28,2.91),(0,2.91)]),('  frame slide = '+pl((0,1,0),(1,0,0)),SEAT))
part('nozzle_block','Syringe pivot',pr(CREAM),'''  // Clamps the front of the syringe. Two round pins turn in the rails
  sketch side on yz(-0.35 inch) { block = '''+octo(-.066,-.33,.52,.33,.07)+''' }
  block = extrude(side, 0.7 inch)
  sketch pin_plan on yz(-0.72 inch) { pin = circle(d: 0.16 inch) }
  pins = extrude(pin_plan, 1.44 inch)
  sketch shoulder_plan on yz(-0.57 inch) { shoulder = circle(d: 0.3 inch) }
  shoulders = extrude(shoulder_plan, 1.14 inch)
  sketch bore_plan on xz(-0.6 inch) { bore = circle(d: 0.55 inch) }
  bore = cut(bore_plan, depth: 0.0001 inch)'''.replace('''  sketch bore_plan on xz(-0.6 inch) { bore = circle(d: 0.55 inch) }
  bore = cut(bore_plan, depth: 0.0001 inch)''','''  sketch bore_plan on xy { half = %s }
  bore = cut(bore_plan, axis: y)'''%poly([(0,-.3),(.2,-.3),(.2,.2),(FIT.SYRINGE/50.8,.2),(FIT.SYRINGE/50.8,.8),(0,.8)]))+'''
  // why: this slit lets the pocket spring open and pinch the syringe, with no glue
  sketch slit_plan on xy(-0.1 inch) { slit = rect(0.07 inch, 0.8 inch, center: [0, 0.45 inch]) }
  slit = cut(slit_plan, depth: 0.5 inch)
  // why: it prints on this face. The pins get a narrow flat there, so they start on the bed and need no supports
  flat = cut(above: xz(0.066 inch))''',(SEAT,bed((0,-.066,0),(0,-1,0),(1,0,0))))
part('hose','Hose',['material "Silicone" (density: 1150 kg/m3)','color "#cfe3ea"','bought','designation "soft silicone tube, 3 mm ID x 5 mm OD, one 12 in piece for both syringes"'],'''  // why: the hole is 1 mm smaller than the tip, so it squeezes hard and needs no clamp
  // rough: only the end of the hose, stretched 1/4 in over the tip. One long piece joins both syringes
  sketch end on xz(-0.1 inch) { ring = circle(d: 6 mm) - circle(d: 4.2 mm) }
  hose = extrude(end, 1 inch)'''.replace('{ ring = circle(d: 6 mm) - circle(d: 4.2 mm) }','{\n    outside = circle(d: 5.8 mm)\n    inside = circle(d: 4.2 mm)\n    ring = outside - inside\n  }'))
part('plunger_cap','Plunger cap',pr(CREAM)+['// why: syringes differ in length, so measure one and set this before printing','param shut = 2.71 inch in 2.2..2.75 inch "Shut syringe, barrel shoulder to thumb plate"'],'''  // The thumb plate drops in from the top. A tongue takes the pin
  // why: both slots open upward and the tongue slopes at 45 degrees underneath, so it prints without supports
  sketch side on yz(-0.36 inch) { block = rect(0.22 inch, 0.64 inch, center: [shut + 0.15 inch, 0]) }
  block = extrude(side, 0.72 inch)
  sketch tongue_plan on yz(-0.09 inch) {
    eye = circle(d: 0.26 inch, center: [%s, 0])
    arm = polygon([[shut + 0.2 inch, 0.13 inch], [%s, 0.13 inch], [%s, -0.0919 inch], [%s, -0.32 inch], [shut + 0.2 inch, -0.32 inch]])
    bore = circle(d: 3.4 mm, center: [%s, 0])
    outline = eye + arm - bore
  }
  tongue = extrude(tongue_plan, 0.18 inch)
  sketch plate_plan on xy(0.33 inch) { plate = rect(0.57 inch, 0.09 inch, center: [0, shut + 0.165 inch]) }
  plate_slot = cut(plate_plan, depth: 0.62 inch)
  sketch rod_plan on xy(0.33 inch) { rod = rect(0.23 inch, 0.2 inch, center: [0, shut + 0.06 inch]) }
  rod_slot = cut(rod_plan, depth: 0.45 inch)'''%(I(Lr),I(Lr),I(Lr+.0919),I(Lr+.0919-.2281),I(Lr)),(SEAT,'  frame eye = '+pl((-1,0,0),(0,1,0),(0,Lr,0)),'  // This side goes on the printer bed, so nothing needs supports\n  frame print_bed = place(origin: [0, shut + 0.15 inch, -0.32 inch], z: [0, 0, -1], x: [1, 0, 0])'))
rod_wheel('dump_rim','Dump truck rim',1.2,.45,CREAM,5,groove=.05)
tyre('dump_tire','Dump truck TPU tire',1.5,1.2,.45,16,.16)
part('syringe_cradle','Syringe cradle',pr(ORG),'''  // Holds the hand syringe on the table
  sketch foot_plan on xy { foot = rect(1.3 inch, 1.9 inch, center: [0, 1.25 inch], corner: 0.15 inch) }
  foot = extrude(foot_plan, 0.12 inch)
  sketch arm_plan on xz(-0.5 inch) {
    arm = rect(0.9 inch, 0.75 inch, center: [0, 0.4 inch], corner: 0.08 inch)
    notch = circle(d: 0.57 inch, center: [0, 0.7 inch])
    outline = arm - notch
  }
  arm_front = extrude(arm_plan, 0.16 inch, down: true)
  sketch arm_plan_2 on xz(-1.85 inch) {
    arm = rect(0.9 inch, 0.75 inch, center: [0, 0.4 inch], corner: 0.08 inch)
    notch = circle(d: 0.57 inch, center: [0, 0.7 inch])
    outline = arm - notch
  }
  arm_back = extrude(arm_plan_2, 0.16 inch, down: true)''')
k.sides('dump_rail',.6,.6+T);k.fix('cab_floor','dump_cab_floor');k.fix('cab','dump_cab',at=up())
r=k.axle('rear_axle',1.7,.75);k.wheels('rear_axle','dump_rim',tyre='dump_tire');k.axle('front_axle',-2.6,.75,lead=(r,1));k.wheels('front_axle','dump_rim',tyre='dump_tire')
for s_,o_ in((1,'right'),(-1,'left')): k.fix('hinge_pin_'+o_,'bed_pin',at=(s_*.6,HY,HZ),z=(-s_,0,0),x=(0,1,0),fr='hub');k.screw((s_*(.6+T),HY,HZ),(s_,0,0),'hinge_pin_'+o_)
capfile('dump_truck',ORG)
for s_,o_ in((1,'right'),(-1,'left')):
    for y_ in(-2.87,-1.92): k.cap('side_'+o_,(s_*(.6+T/2),y_,1.65+T))
for y,z,nm in((-3.0,1.15,'standoff_1'),(2.35,1.0,'standoff_2')): k.spacer(nm,y,z,.6,.725)
for s in(1,-1): k.screw((s*.93,-2.4,1.65),(0,0,-1),'cab',.4)
k.frame('bed_hinge_spot',(0,HY,HZ),(-1,0,0),(0,1,0));k.use('bed_floor','bed_floor')
k.j.append('  // Push the hand syringe and the bed tips\n  joint tip = revolute(bed_hinge_spot, bed_floor.hinge, same_way: true, limit: 0..45 deg)')
k.fix('bed_side_right','bed_side',parent='bed_floor.seat',off=pl((0,0,1),(1,0,0),(1.2,0,0)));k.fix('bed_side_left','bed_side',parent='bed_floor.seat',off=pl((0,0,1),(1,0,0),(-1.2-T,0,0)))
for a in('bed_front','bed_hinge','bed_eye'): k.fix(a,a,parent='bed_floor.seat')
k.use('barrel','syringe_barrel');k.frame('barrel_spot',(0,PY_,PZ),(-1,0,0),(0,1,0))
k.j.append('  joint barrel_swing = revolute(barrel_spot, barrel.pivot, same_way: true, free: true, at: %.3f deg)'%-ang)
k.fix('syringe_pivot','nozzle_block',parent='barrel.seat');k.fix('hose_end','hose',parent='barrel.seat');k.grip('barrel','hose_end',.15)
k.use('plunger','syringe_plunger');k.j.append('  joint push = prismatic(barrel.slide, plunger.slide, same_way: true, free: true, at: 0 mm)')
k.use('plunger_cap','plunger_cap');k.j.append('  joint plunger_cap_fix = fixed(plunger.seat, plunger_cap.seat, same_way: true)')
k.j.append('  close push_pin = revolute(plunger_cap.eye, bed_eye.eye, same_way: true)')
k.fix('cross_screw','m3_screw',parent='bed_eye.eye',off=pl((0,0,-1),(1,0,0),(0,0,-.22)));k.fit.append('  fit eye_thread = threaded(cross_screw, bed_eye)')
for s_ in(1,-1):
    for y_ in(-.15,2.15): k.cap('bed_floor',(s_*(1.2+T),y_,1.75+T/2),(s_,0,0),(0,0,1),parent='bed_floor.seat')
k.grip('barrel','syringe_pivot',.2)
for x,y in((.35,2.34),(-.35,2.34),(0,1.5),(0,1.75)):
    k.n+=1;k.fix('screw_%d'%k.n,'m3_screw',parent='bed_floor.seat',off=pl((0,0,1),(1,0,0),(x,y,1.75+T)));k.fit.append('  fit thread_%d = threaded(screw_%d, %s)'%(k.n,k.n,'bed_hinge' if y>2 else 'bed_eye'))
k.fix('cradle','syringe_cradle',at=(3.1,-1.2,0));k.fix('hand_barrel','syringe_barrel',at=(3.1,-1.2,.7));k.fix('hand_plunger','syringe_plunger',at=(3.1,-.1,.7))
k.write()
# ================= 7 toy tank
k=Kit('tank','Toy tank')
ty=(-1.8,-.6,.6,1.8)
ply('tank_side','Tank side','yz',0,[poly([(-2.75,1.05),(-2.2,.3),(2.2,.3),(2.7,1.05),(2.45,1.9),(-2.0,1.9)],.15),tab(-1.1,2.025,1.8),tab(1.5,2.025,1.8)],[h for y in ty for h in rod(y,.65)]+[ci(-2.2,1.15,SC),ci(2.1,1.35,SC)],why='Holds four axles. Tabs take the deck')
ply('tank_deck','Tank deck','xy',1.9,[rc(-2,-1.95,2,2.5,.4)],[rc(s*1.0125-.0625,a,s*1.0125+.0625,b) for s in(1,-1) for a,b in((-1.3,-.9),(1.3,1.7))]+[ci(0,.3,SC),poly([(-.24,-1.2),(.24,-1.2),(0,-1.62)])],color=GRN,why='The turret turns on one screw in the middle. The triangle points to the front')
solid('tank_nose','Tank nose',GRN,.93,[(-2.02,.55),(-2.4,.55),(-2.9,1.1),(-2.3,1.88),(-2.02,1.88)],.08,'''  // A smile, so it reads as a cartoon
  sketch smile_plan on xz(3.2 inch) { smile = stroke([-0.4 inch, 1.42 inch], arc([0.4 inch, 1.42 inch], through: [0, 1.18 inch]), width: 0.09 inch)
    eyes = circle(d: 0.17 inch, center: [0.32 inch, 1.64 inch]) + circle(d: 0.17 inch, center: [-0.32 inch, 1.64 inch])
    face = smile + eyes }
  face = cut(smile_plan, depth: 0.82 inch)
  mounts = hole(body.end, at: [-2.2 inch, 1.15 inch], d: 2.6 mm)''',fil=.06,down=4)
rod_wheel('tank_wheel','Tank wheel',1.1,.45,CREAM,5,rimt=.17,groove=.075)
TE=1.8-FIT.TREAD_STRETCH/100*(7.2+math.pi*1.1)/4   # half the length of the straight run
part('tank_tread','TPU tread',tpu(),('''  // A flexible belt printed on its side in TPU. 
  // why: drawn a little short, so the belt stretches %s percent over the wheels. More would drag, and the tank would slide with its treads still
  sketch side on yz(-0.25 inch) {
    outside = slot(from: [-@@, 0.65 inch], to: [@@, 0.65 inch], width: 1.22 inch)
    lugs_low = repeat(rect(0.16 inch, 0.1 inch, center: [0, 0.05 inch]), at: row(from: [-@@, 0], to: [@@, 0], count: 13))
    lugs_high = repeat(rect(0.16 inch, 0.1 inch, center: [0, 1.25 inch]), at: row(from: [-@@, 0], to: [@@, 0], count: 13))
    lugs_front = move(spin(rect(0.1 inch, 0.16 inch, center: [0.6 inch, 0]), count: 12), by: [-@@, 0.65 inch])
    lugs_back = move(spin(rect(0.1 inch, 0.16 inch, center: [0.6 inch, 0]), count: 12), by: [@@, 0.65 inch])
    inside = slot(from: [-@@, 0.65 inch], to: [@@, 0.65 inch], width: 1.1 inch)
    outline = outside + lugs_low + lugs_high + lugs_front + lugs_back - inside
  }
  tread = extrude(side, 0.5 inch)
  // A rib round the inside keeps the tread on the wheels as it runs. Its sides slope, so it prints without supports
  sketch rib_plan on yz(-0.075 inch) {
    rib_outside = slot(from: [-@@, 0.65 inch], to: [@@, 0.65 inch], width: 1.12 inch)
    rib_inside = slot(from: [-@@, 0.65 inch], to: [@@, 0.65 inch], width: 1 inch)
    rib = rib_outside - rib_inside
  }
  guide_rib = extrude(rib_plan, 0.15 inch)
  rib_slopes = chamfer(edges(guide_rib.start + guide_rib.end, guide_rib.side(rib_inside)), 0.047 inch)'''%n(FIT.TREAD_STRETCH)).replace('@@',I(TE)))
part('tank_turret','Turret',pr(GRN),'''  // One plain round dome. It turns by hand
  sketch half on xz { half = path([0, 0], line([1.08 inch, 0]), line([1.08 inch, 0.42 inch]), arc([0.5 inch, 0.95 inch], through: [0.93 inch, 0.8 inch]), line([0, 0.95 inch])) }
  dome = revolve(half, axis: y)
  // The peg doll looks out of the top
  hatch = hole(dome.top, at: [0, 0.18 inch], d: 0.64 inch, depth: 0.55 inch)
  // A blind hole for the peg at the front
  sketch peg_plan on xz(1.3 inch) {
    round_hole = circle(d: 0.4 inch, center: [0, 0.62 inch])
    roof = '''+tear(0,.62,.4,0,1)+'''
    socket = round_hole + roof
  }
  peg_socket = cut(peg_plan, depth: 0.72 inch)
  pivot = hole(dome.bottom, at: [0, 0], d: 2.6 mm, depth: 0.36 inch)''',(SEAT,))
part('tank_peg','Front peg',tpu(CREAM),'''  // A short solid rubber peg with a fat flat end, all one piece. It pushes into the dome and grips
  sketch half on xy { half = polygon([[0, -0.6 inch], [0.185 inch, -0.6 inch], [0.206 inch, -0.65 inch], [0.206 inch, -1.4 inch], [0.28 inch, -1.45 inch], [0.28 inch, -1.7 inch], [0.23 inch, -1.75 inch], [0, -1.75 inch]]) }
  peg = revolve(half, axis: y)''')
k.sides('tank_side',.95,.95+T);k.fix('deck','tank_deck');k.fix('nose','tank_nose')
r=None
for i,y in enumerate(ty):
    a='axle_%d'%(i+1);t=k.axle(a,y,.65,lead=(r,1) if r else None);r=r or t;k.wheels(a,'tank_wheel')
TX=FACE+WW['tank_wheel']/2
k.fix('tread_right','tank_tread',at=(TX,0,0));k.fix('tread_left','tank_tread',at=(-TX,0,0))
for s_ in('right','left'):
    for a_ in(1,4): k.fit.append('  fit stretch_%s_%d = pinched(tread_%s, axle_%d_%s, by: 0.5 mm)'%(s_,a_,s_,a_,s_))
for s in(1,-1): k.screw((s*(.95+T),-2.2,1.15),(s,0,0),'nose')
k.spacer('standoff',2.1,1.35,.95,1.075)
k.use('turret','tank_turret');k.frame('turret_spot',(0,.3,2.04+E),(0,0,1),(1,0,0));k.j.append('  joint turret_turn = revolute(turret_spot, turret.seat, same_way: true, limit: -180..180 deg)')
k.fix('peg','tank_peg',parent='turret.seat',off=pl((0,0,1),(1,0,0),(0,0,.62)));k.grip('peg','turret',.2)
capfile('tank',GRN)
for s_,o_ in((1,'right'),(-1,'left')):
    for y_ in(-1.1,1.5): k.cap('side_'+o_,(s_*(.95+T/2),y_,1.9+T))
k.fix('driver','peg_doll',parent='turret.seat',off=pl((0,0,1),(1,0,0),(0,.18,.4)))
k.screw((0,.3,1.9),(0,0,-1),'turret',.4)
k.write()
# ================= 8 paddle boat
k=Kit('paddle_boat','Rubber-band paddle boat',(0,0,-.15))  # why: the floats reach 0.15 in below the drawing's zero
FX,FZ=2.35,1.1   # the middle of each float
def arch(s):
    # a wide cut for any noodle from 2.25 to 2.6 in, with three blunt teeth that press into the foam
    return [ci(s*FX,FZ,2.6)]
NT=FIT.NOODLE_TEETH/50.8
def teeth(s): return [slot((s*FX+1.42*math.cos(math.radians(a)),FZ+1.42*math.sin(math.radians(a))),(s*FX+NT*math.cos(math.radians(a)),FZ+NT*math.sin(math.radians(a))),.2) for a in(90,-6,186)]
part('float','Foam float',['material "PE foam" (density: 30 kg/m3)','color "%s"'%TURQ,'made by saw','or bought','designation "7 in length of 2.5 in pool noodle"'],'''  // A slice of pool noodle. It can't fill with water
  sketch end on xz(-3.5 inch) { ring = circle(d: 2.5 inch, center: [0, 1.1 inch]) - circle(d: 1 inch, center: [0, 1.1 inch]) }
  float = extrude(end, 7 inch)
  soft = fillet(edges(float.end + float.start, float.side(ring), convex), 0.12 inch)''')
files['float.part']=files['float.part'].replace('{ ring = circle(d: 2.5 inch, center: [0, 1.1 inch]) - circle(d: 1 inch, center: [0, 1.1 inch]) }','{\n    tube = circle(d: 2.5 inch, center: [0, 1.1 inch])\n    middle = circle(d: 1 inch, center: [0, 1.1 inch])\n    ring = tube - middle\n  }').replace('\n  soft = fillet(edges(float.end + float.start, float.side(ring), convex), 0.12 inch)','')
ply('boat_frame','Boat cross frame','xz',0,[rc(-4.05,.8,4.05,2.65,.3),rc(1.75,1.6,4.05,2.9,.25),rc(-4.05,1.6,-1.75,2.9,.25),tab(1.15,2.775,2.6),tab(-1.15,2.775,2.6)],arch(1)+arch(-1)+[rc(-.65,.5,.65,1.7,.1)],why='Snaps down over both foam floats')
# the teeth go back in after the round cuts
_f=files['boat_frame.part'];_t=teeth(1)+teeth(-1)
_f=re.sub(r'(    outline = .*)\n',lambda m:'    // Blunt teeth press into the foam, so noodles from 2.25 to 2.6 in all stay on\n'+''.join('    tooth_%d = %s\n'%(i+1,t) for i,t in enumerate(_t))+m.group(1)+' + '+' + '.join('tooth_%d'%(i+1) for i in range(len(_t)))+'\n',_f,count=1)
files['boat_frame.part']=_f
AX_=.9125   # why: this far apart, two #19 bands folded double is already a little stretched
ply('boat_deck','Boat deck','xy',2.65,[poly([(-1.6,-2.4),(0,-3.6),(1.6,-2.4),(1.6,1.9),(-1.6,1.9)],.3)],[rc(s*1.15-.2,a-.125,s*1.15+.2,a) for s in(1,-1) for a in(-2.0,.1)]+[rc_(s*AX_-SW/2,a,s*AX_+SW/2,b) for s in(1,-1) for a,b in((.6,1.0),(1.35,1.75))]+[rep('circle(d: 0.134 inch)',[(.6,-1.35),(-.6,-1.35),(0,-2.5)])],why='Drops over the tabs on the frames and stern arms')
ply('boat_arm','Stern arm','yz',0,[poly([(.4,2.65),(.4,2.15),(2.2,.72),(3.05,.72),(3.15,1.35),(2.3,2.65)],.12),tab(.8,2.775,2.5),tab(1.55,2.775,2.5)],['stroke([%s, %s, %s], width: 0.16 inch)'%(P(2.75,.965),P(2.75,1.4),P(3.6,1.4))],why='The band goes in at the back and drops down into the hook, so it can not fall out')
ply('boat_paddle','Paddle blade','xy',-T/2,[rc(-.7,-1.15,.7,1.15,.1)],[rc(0,-.0625,.8,.0625)],color=TURQ,why='Two of these slide together to make the paddle wheel',frames=(HUB,))
part('paddle_band','Paddle rubber band',['material "Rubber" (density: 930 kg/m3)','color "#c98f4a"','bought','designation "#19 rubber band, 3-1/2 x 1/16 in, two per boat"'],'''  // rough: two bands together, folded double. It runs down both sides of the crossed blades and hooks on both arms
  sketch strand_plan on yz(-0.8 inch) { strands = circle(d: 0.075 inch, center: [0.102 inch, 0.102 inch]) + circle(d: 0.075 inch, center: [-0.102 inch, -0.102 inch]) }
  strands = extrude(strand_plan, 1.6 inch)
  sketch right_plan on yz(0.72 inch) { right_link = slot(from: [-0.102 inch, -0.102 inch], to: [0.102 inch, 0.102 inch], width: 0.075 inch) }
  right_link = extrude(right_plan, 0.08 inch)
  sketch left_plan on yz(-0.8 inch) { left_link = slot(from: [-0.102 inch, -0.102 inch], to: [0.102 inch, 0.102 inch], width: 0.075 inch) }
  left_link = extrude(left_plan, 0.08 inch)
  sketch right_end on yz(0.75 inch) { hook = circle(d: 0.12 inch) }
  right_hook = extrude(right_end, 0.26 inch)
  sketch left_end on yz(-1.01 inch) { hook = circle(d: 0.12 inch) }
  left_hook = extrude(left_end, 0.26 inch)''',(HUB,))
part('boat_cabin','Boat cabin',pr(TURQ),'''  // The side view, made as wide as the cabin
  // why: it prints standing on its roof, with every edge at 45 degrees or steeper, so it needs no supports
  sketch side on yz(-0.8 inch) { profile = %s }
  body = extrude(side, 1.6 inch)
  // The bottom edge stays square, so the walls stand flat on the deck
  soft = chamfer(edges(body.start + body.end, body.side(profile.edge[1]) + body.side(profile.edge[2]) + body.side(profile.edge[3])) + edges(body.side(profile.edge[2]), body.side(profile.edge[1]) + body.side(profile.edge[3])), 0.08 inch)
  hollow = shell(open: body.side(profile.edge[0]), wall: 0.09 inch)
  sketch port_plan on yz { ports = circle(d: 0.45 inch, center: [-0.75 inch, 3.5 inch]) + circle(d: 0.45 inch, center: [-0.05 inch, 3.5 inch]) }
  ports = cut(port_plan)
  sketch front_plan on xz(1.8 inch) { window = %s }
  front_window = cut(front_plan, depth: 1.2 inch)
  // The chimney plugs in here
  sketch plug_plan on xy(4.3 inch) { plug = circle(d: 0.41 inch, center: [0, -0.1 inch]) }
  plug = cut(plug_plan, depth: 0.4 inch)
  // Two ears for the screws, sloped on top
  sketch ear_plan on yz { ear = %s }
  right_ear = extrude(ear_plan, 0.28 inch, from: 0.44 inch)
  left_ear = extrude(ear_plan, 0.28 inch, from: 0.44 inch, down: true)
  sketch mount_plan on xy(3.13 inch) { mounts = circle(d: 2.6 mm, center: [0.6 inch, -1.35 inch]) + circle(d: 2.6 mm, center: [-0.6 inch, -1.35 inch]) }
  mounts = cut(mount_plan, depth: 0.5 inch)'''%(poly([(-1.25,2.775),(.4,2.775),(.4,4.1),(-1.0,4.1)]),poly([(-.4,3.75),(-.4,3.55),(-.09,3.24),(.09,3.24),(.4,3.55),(.4,3.75)]),poly([(-1.2,2.775),(-1.51,2.775),(-1.51,3.1),(-1.1,3.51)])),(SEAT,bed((0,-.3,4.1),(0,0,1),(1,0,0))))
turned('boat_chimney','Boat chimney',CREAM,[(0,-.3),(.15,-.3),(.225,-.17),(.225,-.14),(.195,-.1),(.195,.005),(.28,.005),(.25,.9),(.32,.92),(.32,1.05),(.2,1.05),(.2,.8),(0,.6)],head=tpu(CREAM),frames=(SEAT,bed((0,0,1.05),(0,0,1),(1,0,0))))
for s,nm in((1,'right'),(-1,'left')): k.fix('float_'+nm,'float',at=(FX*s,0,0))
k.fix('frame_front','boat_frame',at=(0,-2.0,0));k.fix('frame_back','boat_frame',at=(0,.1,0));k.fix('deck','boat_deck')
k.fix('arm_right','boat_arm',at=(AX_-T/2,0,0));k.fix('arm_left','boat_arm',at=(-AX_-T/2,0,0))
k.use('paddle_1','boat_paddle');k.frame('paddle_spot',(0,2.75,1.05),(1,0,0),(0,1,0));k.j.append('  joint paddle_turn = revolute(paddle_spot, paddle_1.hub, same_way: true, limit: -720..720 deg, at: 30 deg)')
k.fix('paddle_2','boat_paddle',fr='hub',parent='paddle_1.hub',off=pl((0,0,-1),(0,1,0)))
k.fix('band','paddle_band',fr='hub',parent='paddle_1.hub')
k.fix('cabin','boat_cabin',at=up());k.fix('chimney','boat_chimney',at=(0,-.1,4.1+E))
k.doll('captain',0,-2.5,2.65+T)
capfile('paddle_boat',TURQ)
for s_,o_ in((1,'right'),(-1,'left')):
    for y_ in(.8,1.55): k.cap('arm_'+o_,(s_*AX_,y_,2.65+T))
    for y_,f_ in((-2.0,'front'),(.1,'back')): k.cap('frame_'+f_,(s_*1.15,y_-T/2,2.65+T),(0,0,1),(0,1,0));k.grip('float_'+o_,'frame_'+f_,.7)
for x in(.6,-.6): k.screw((x,-1.35,2.65),(0,0,-1),'cabin',.28)
k.write()
# ================= 9 moon rover
k=Kit('moon_rover','Rocker-bogie moon rover')
RY,RZ=.6,2.2; BY,BZ=-1.35,1.1   # why: the small arm's pivot sits low, so the front wheel climbs a step and doesn't dig in
ply('rover_side','Rover body side','yz',0,[poly([(-1.9,1.85),(1.7,1.85),(2.0,2.2),(2.0,2.8),(-1.9,2.8)],.15),tab(.15,2.925,2.7)],[ci(RY,RZ,SC),ci(1.12,2.2,SC),ci(-1.55,2.2,SC),ci(1.7,2.3,SC),poly([(-1.25,2.05),(-.55,2.05),(-.9,2.6)],.06),poly([(.2,2.6),(-.5,2.6),(-.15,2.05)],.06)],why='Triangles keep it light and stiff')
ply('rover_deck','Solar deck','xy',2.8,[rc(-1.9,-1.9,1.9,2.2,.2)],[rc(s*1.0125-.0625,a,s*1.0125+.0625,b) for s in(1,-1) for a,b in((-.05,.35),)]+[ci(0,-1.4,SC),ci(.0,1.75,SC)],color=MAG,why='A wide deck for the solar cells',extra='''  // Solar cell lines, engraved by the laser
  sketch cell_plan on panel.top { cells = repeat(rect(0.03 inch, 2 inch, center: [0, 0.15 inch]), at: row(from: [-1.5 inch, 0], to: [1.5 inch, 0], count: 7))
    rows = repeat(rect(3.03 inch, 0.03 inch), at: row(from: [0, -0.85 inch], to: [0, 1.15 inch], count: 5))
    grid_lines = cells + rows }
  cells = cut(cell_plan, depth: 0.02 inch)''')
def star(x,y,R): return poly([(x+(R if i%2==0 else R*.45)*math.sin(i*math.pi/5),y+(R if i%2==0 else R*.45)*math.cos(i*math.pi/5)) for i in range(10)])
ply('rover_rocker','Rocker arm','yz',0,[slot((0,0),(2.7-RY,.75-RZ),.85,.5),slot((0,0),(BY-RY,BZ-RZ),.85,.5),ci(2.7-RY,.75-RZ,.5),ci(.26,0,1.06),ci(BY-RY,BZ-RZ,.5),ci(.62*(2.7-RY),.62*(.75-RZ),.56)],[ci(0,0,.315),ci(.52,0,.315),ci(2.7-RY,.75-RZ,SC),ci(BY-RY,BZ-RZ,SC),star(.62*(2.7-RY),.62*(.75-RZ),.16)],color=MAG,why='The big arm. The star marks the end for the back wheel, and it goes right through, so it shows on both faces',
 frames=(HUB,'  frame bogie = '+pl((1,0,0),(0,1,0),(0,BY-RY,BZ-RZ)),'  frame wheel = '+pl((1,0,0),(0,1,0),(0,2.7-RY,.75-RZ))))
ply('rover_bogie','Bogie arm','yz',0,[slot((0,0),(-2.7-BY,.75-BZ),.62,.46),slot((0,0),(-BY,.75-BZ),.62,.46),ci(-2.7-BY,.75-BZ,.46),ci(0,0,.6),ci(-BY,.75-BZ,.46)],[ci(0,0,.315),ci(-2.7-BY,.75-BZ,SC),ci(-BY,.75-BZ,SC)],why='The small arm. It tips so both front wheels stay on the ground',
 frames=(HUB,'  frame wheel_front = '+pl((1,0,0),(0,1,0),(0,-2.7-BY,.75-BZ)),'  frame wheel_middle = '+pl((1,0,0),(0,1,0),(0,-BY,.75-BZ))))
wheel('rover_rim','Rover rim',1.2,.5,CREAM,5,bore=.315,hub=.5,groove=.05,boss=.11)
tyre('rover_tire','Rover TPU tire',1.5,1.2,.5,12,.13)
part('mast_foot','Mast foot',tpu(CREAM),'''  // Soft, so it grips the mast with no glue. One screw comes up from below
  sketch plan on xy { foot = circle(d: 0.8 inch) }
  foot = extrude(plan, 0.74 inch)
  soft = chamfer(edges(foot.top, foot.sides), 0.12 inch)
  bore = hole(foot.top, at: [0, 0], d: 0.24 inch, depth: 0.36 inch)
  mount = hole(foot.bottom, at: [0, 0], d: 2.6 mm, depth: 0.355 inch)''')
part('rover_mast','Camera mast',pr(CREAM),'''  // why: printed to length, so nobody has to saw a dowel
  sketch end on xy(-0.8 inch) { mast = circle(d: 0.25 inch) }
  mast = extrude(end, 1.6 inch)
  tips = chamfer(edges(mast.start + mast.end, mast.sides), 0.02 inch)
  // why: a narrow flat at the back, so it prints lying down. That is stronger, and it can't fall over on the printer
  flat = cut(below: xz(-0.104 inch))''',(SEAT,bed((0,.104,0),(0,1,0),(0,0,1))))
part('rover_head','Camera head',tpu(MAG),'''  // Two eyes on a neck that turns on the mast
  // why: it prints lying on its back, so the eyes point up and nothing needs supports
  sketch plan on xy { head = %s }
  head = extrude(plan, 0.75 inch)
  soft = chamfer(edges(head.top + head.bottom, head.sides), 0.08 inch)
  sketch eye_plan on xz(0.33 inch) { eyes = circle(d: 0.56 inch, center: [0.36 inch, 0.38 inch]) + circle(d: 0.56 inch, center: [-0.36 inch, 0.38 inch]) }
  eyes = extrude(eye_plan, 0.14 inch)
  sketch pupil_plan on xz(0.6 inch) { pupils = circle(d: 0.3 inch, center: [0.36 inch, 0.38 inch]) + circle(d: 0.3 inch, center: [-0.36 inch, 0.38 inch]) }
  pupils = cut(pupil_plan, depth: 0.25 inch)
  sketch bore_plan on xy(0.45 inch) {
    round_hole = circle(d: 0.243 inch)
    roof = %s
    bore = round_hole + roof
  }
  bore = cut(bore_plan, depth: 0.6 inch)'''%(poly([(-.75,-.35),(.75,-.35),(.75,.2),(.6,.35),(-.6,.35),(-.75,.2)],[.2,.2,0,0,0,0]),tear(0,0,.243,0,-1)),(SEAT,bed((0,.35,.38),(0,1,0),(1,0,0))))
part('rover_dish','Dish antenna',pr(CREAM),'''  // A deep dish on a stalk
  // why: the dish opens at 45 degrees or steeper, so it prints without supports
  sketch stalk_plan on xy { stalk = circle(d: 0.45 inch) }
  stalk = extrude(stalk_plan, 0.4 inch)
  sketch half on xz { half = %s }
  dish = revolve(half, axis: y)
  sketch horn_plan on xy(0.44 inch) { horn = circle(d: 0.18 inch) }
  horn = extrude(horn_plan, 0.5 inch)
  mount = hole(stalk.bottom, at: [0, 0], d: 2.6 mm, depth: 0.36 inch)'''%poly([(0,.24),(.225,.24),(.5,.515),(.65,.69),(.76,.86),(.82,.99),(.75,1.0),(.69,.885),(.59,.73),(.45,.565),(.335,.45),(0,.45)]))
k.sides('rover_side',.95,.95+T);k.fix('deck','rover_deck')
for y,z,nm in((-1.55,2.2,'standoff_1'),(1.7,2.3,'standoff_2')): k.spacer(nm,y,z,.95,1.075)
wl=0
for s,nm in((1,'right'),(-1,'left')):
    X=(s,0,0)
    # arms mirror by flipping: outward axis is local +X; y mirrored by z flip not possible, so keep +X axis and shift
    k.use('rocker_'+nm,'rover_rocker');k.frame('rocker_%s_spot'%nm,(1.075+T if s>0 else -1.075-2*T,RY,RZ),(1,0,0),(0,1,0))
    k.j.append('  joint rocker_%s_swing = %s'%(nm,'revolute(rocker_right_spot, rocker_right.hub, same_way: true, limit: -12..12 deg)' if s>0 else 'fixed(rocker_left_spot, rocker_left.hub, same_way: true)'))
    k.use('bogie_'+nm,'rover_bogie')
    dx=T+.125 if s>0 else -T-.125   # why: a ring under the bogie arm, so every short pin is the same
    k.j.append('  joint bogie_%s_swing = revolute(rocker_%s.bogie, bogie_%s.hub, same_way: true, limit: -20..20 deg, offset_a: %s)'%(nm,nm,nm,pl((0,0,1),(1,0,0),(0,0,dx))))
    R_=s>0
    O=((0,0,1),(1,0,0),(0,0,T)) if R_ else ((0,0,-1),(1,0,0),(0,0,0))      # outer face of an arm, pointing out
    N=((0,0,-1),(1,0,0),(0,0,0)) if R_ else ((0,0,1),(1,0,0),(0,0,T))      # inner face, pointing in
    for w,par in(('back','rocker_%s.wheel'%nm),('front','bogie_%s.wheel_front'%nm),('middle','bogie_%s.wheel_middle'%nm)):
        off=T+.37 if R_ else -.37
        k.use('%s_wheel_%s'%(w,nm),'rover_rim')
        k.j.append('  joint %s_wheel_%s_turn = revolute(%s, %s_wheel_%s.hub, same_way: true, limit: -720..720 deg, offset_a: %s)'%(w,nm,par,w,nm,pl((0,0,-1) if R_ else (0,0,1),(1,0,0),(0,0,off))))
        k.fix('%s_tire_%s'%(w,nm),'rover_tire',fr='hub',parent='%s_wheel_%s.hub'%(w,nm))
        k.pin('%s_pin_%s'%(w,nm),.635,.08,par,O,N)
    k.pin('bogie_pin_'+nm,.14+T,.11,'rocker_%s.bogie'%nm,O,N)
    k.fix('bogie_spacer_'+nm,'spacer',fr='hub',parent='rocker_%s.bogie'%nm,off=pl((0,0,1),(1,0,0),(0,0,T+.0625 if R_ else -.0625)),length=.12)
    k.fix('pivot_spacer_'+nm,'spacer',at=(s*(1.0125+T),RY,RZ),z=(1,0,0),x=(0,1,0),fr='hub',length=.12)
    k.pin('pivot_pin_'+nm,.14+T,.11,None,((s,0,0),(0,1,0),(s*(.95+T),RY,RZ)),((-s,0,0),(0,1,0),(s*.95,RY,RZ)))
# why: with both arms loose the body would nod, so the left arm is locked by a second pin
k.fix('lock_spacer','spacer',at=(-1.0125-T,1.12,RZ),z=(1,0,0),x=(0,1,0),fr='hub',length=.12)
k.pin('lock_pin',.14+T,.11,None,((-1,0,0),(0,1,0),(-.95-T,1.12,RZ)),((1,0,0),(0,1,0),(-.95,1.12,RZ)))
k.fix('mast_foot','mast_foot',at=(0,-1.4,2.8+T));k.fix('mast','rover_mast',at=(0,-1.4,4.11+E))
k.use('head','rover_head');k.frame('head_spot',(0,-1.4,4.47+E),(0,0,1),(1,0,0));k.j.append('  joint head_turn = revolute(head_spot, head.seat, same_way: true, limit: -90..90 deg)')
k.fix('dish','rover_dish',at=(0,1.75,2.8+T))
capfile('moon_rover',MAG)
for s_,o_ in((1,'right'),(-1,'left')): k.cap('side_'+o_,(s_*(.95+T/2),.15,2.8+T))
k.grip('mast','mast_foot',.2);k.grip('mast','head',.2)
for y,nm in((-1.4,'mast_foot'),(1.75,'dish')): k.screw((0,y,2.8),(0,0,-1),nm,.28)
k.write()
# ================= 10 cable car
TZ=-1.2   # the table top. why: the towers hold the cord this much higher than the first drawing, so the car clears the table when the cord sags
k=Kit('cable_car','Motor cable car',(0,-.9,TZ))
CX=.36   # the middle of the wire clips on the roof
ply('cable_side','Cable car side','yz',0,[rc(-1.85,1.9,1.85,3.9,.4)],[rc(-1.5,2.75,-.1,3.45,.12),rc(.1,2.75,1.5,3.45,.12),rc(-.8,2.1,-.35,2.225),rc(.35,2.1,.8,2.225),rc(-.8,3.6,-.35,3.725),rc(.35,3.6,.8,3.725),ci(-1.6,2.165,SC),ci(1.6,2.165,SC)],color=LIME,why='Big windows. Slots take the floor and the roof')
ply('cable_floor','Cable car floor','xy',2.1,[rc(-.95,-1.4,.95,1.4),rc(-1.075,-.8,1.075,-.35),rc(-1.075,.35,1.075,.8)],[rc(.08+s*.745-.045,-.21,.08+s*.745+.045,.21) for s in(1,-1)],why='Carries the battery box low down, for balance')
ply('cable_roof','Cable car roof','xy',3.6,[rc(-.95,-1.75,.95,1.95),rc(-1.075,-.8,1.075,-.35),rc(-1.075,.35,1.075,.8)],[rc_(-.41,-1.36,-.41+SW,1.36),slot((CX,-1.9),(CX,-1.45),.32)]+[rc(CX-.125,s*CS-.045,CX+.125,s*CS+.045) for s in(1,-1)]+fuse_slots(.2,1.5)+[poly([(-.83,-1.52),(-.53,-1.52),(-.68,-1.2)])],why='The hanger goes up through the long slot. The wire clips ride on top. The battery wires come up through the notch at the edge, clips and all. The triangle shows which way the car goes. That way the motor pulley comes last and grips best',frames=(SEAT,'  frame glide = '+pl((0,1,0),(1,0,0))))
ply('cable_hanger','Hanger','yz',-.41,[poly([(-1.33,3.4),(1.33,3.4),(1.33,6.3),(.8,6.85),(-.8,6.85),(-1.33,6.3)],.12),rc(-1.55,3.35,1.55,3.6,.05)],[slot((-.6,6.44),(-.6,5.87),.26),ci(.6,6.44,SC),rc(-.35,4.2,.35,5.4,.2),ci(-1.22,5.84,SC),ci(.02,5.84,SC),ci(.65,3.97+E,SC),ci(.05,3.97+E,SC)],why='Carries the motor and both pulleys. The long slot leaves room for the small peg on some motors. The foot catches under the roof. Wide sides and a small window keep it stiff when it is pushed sideways')
def pulley(f,title,bore,why):
    part(f,title,tpu(LIME),'''  // Flexible TPU grips the cord, and the V groove keeps it on
  sketch half on xy { section = %s }
  pulley = revolve(half, axis: x)
  // %s
  sketch bore_plan on yz { %s }
  bore = cut(bore_plan)'''%(poly([(-.27,.05),(.18,.05),(.18,.56),(.13,.56),(.04,.4),(-.02,.4),(-.17,.55),(-.2,.55),(-.2,.28),(-.27,.28)]),why,bore),(HUB,'  frame print_bed = place(origin: [0.18 inch, 0, 0], z: [1, 0, 0], x: [0, 1, 0])'))
pulley('drive_pulley','Motor pulley','round_bore = circle(d: 5.3 mm)\n    flats = rect(3.6 mm, 8 mm)\n    bore = round_bore & flats','why: the hole has two flat sides, like the motor shaft, so it can not slip round')
pulley('free_pulley','Free pulley','bore = circle(d: 0.315 inch)','A round hole that spins on the pin')
part('gear_motor','TT gear motor',['mass 30.6 g','color "#f3c022"','bought','designation "TT gear motor, 1:48, 70 x 22 x 18 mm, 28 AWG leads, one or two shafts"'],'''  // rough: the common yellow gear motor, drawn with the second shaft and the small peg that many have
  sketch side on yz(-0.74 inch) { box = rect(0.88 inch, 1.45 inch, center: [0, -0.3 inch], corner: 0.08 inch) }
  gearbox = extrude(side, 0.74 inch)
  sketch can_plan on xy(-1 inch) { can = circle(d: 0.72 inch, center: [-0.37 inch, 0]) }
  can = extrude(can_plan, 1.3 inch, down: true)
  sketch shaft_room_plan on yz { shaft_room = circle(d: 5.6 mm) }
  shaft_room = cut(shaft_room_plan)
  sketch peg_plan on yz(-0.05 inch) { peg = circle(d: 4 mm, center: [0, -0.43 inch]) }
  peg = extrude(peg_plan, 0.13 inch)''',(HUB,))
part('motor_shaft','Motor shaft',['material "Nylon" (density: 1140 kg/m3)','color "#fbfaf4"','bought','designation "comes with the motor"'],'''  // rough: the motor turns this. It sticks out 0.35 in on each side, with two flats 3.7 mm apart
  sketch end on yz(-1.09 inch) {
    round_shaft = circle(d: 5.4 mm)
    flats = rect(3.7 mm, 8 mm)
    shaft = round_shaft & flats
  }
  shaft = extrude(end, 1.44 inch)''',(HUB,))
part('cord','Cord',['material "Nylon" (density: 1140 kg/m3)','color "#eceae0"','bought','designation "1/16 in braided nylon cord, 5 ft"'],'''  // Drawn short here. The real one runs about 1 m between the towers, on one table. The loop hooks on the link
  sketch end on xz(-3 inch) { cord = circle(d: 0.0625 inch) }
  cord = extrude(end, 7.17 inch)
  sketch loop_plan on xy(-0.0312 inch) { loop = stroke([0, 2.98 inch], line([0.235 inch, 3.35 inch]), line([0.235 inch, 3.74 inch]), line([-0.235 inch, 3.74 inch]), line([-0.235 inch, 3.35 inch]), line([0, 2.98 inch]), width: 0.0625 inch) }
  loop = extrude(loop_plan, 0.0625 inch)''')
ply('cable_tower','Cord tower','yz',0,[poly([(1.0,.2),(1.0,.95),(.5,2.0),(.32,7.3),(.15,7.55),(-.4,7.55),(-.55,7.3),(-.85,2.0),(-1.4,.95),(-1.4,.2)],.08)],
 [ci(.13,7.2,.1),ci(-.15,7.2,SC),slot((-.9,6.6),(-.32,6.6),.045),slot((-.9,6.3),(-.32,6.3),.045),ci(.7,.6,SC),ci(-1.1,.6,SC),poly([(.25,1.5),(.12,5.8),(-.3,5.8),(-.55,1.5)],.08)],why='Both towers are the same. The cord weaves through the two top holes and jams in a thin slot. Or the link hangs on the lower of the screw holes'.replace('Or the link hangs on the lower of the screw holes','On the other tower, the link hangs from the bigger top hole'))
part('tower_shoe','Tower shoe',pr(LIME),'''  // why: staff clamp this foot to the table, so the pull of the cord can't tip the tower
  sketch slab_plan on xy { slab = rect(2.2 inch, 2.8 inch, center: [0.05 inch, -0.2 inch], corner: 0.2 inch) }
  slab = extrude(slab_plan, 0.2 inch)
  slab_edge = chamfer(edges(slab.end, slab.sides), 0.06 inch)
  // The tower stands between these two ribs
  sketch rib_plan on yz { rib = %s }
  near_rib = extrude(rib_plan, 0.16 inch, down: true)
  far_rib = extrude(rib_plan, 0.27 inch, from: %s)
  sketch pass_plan on yz(0.05 inch) { pass = %s }
  pass = cut(pass_plan, depth: 0.4 inch)
  sketch bite_plan on yz(%s) { bite = %s }
  bite = cut(bite_plan, depth: 0.25 inch)'''%(poly([(1.0,.15),(1.0,.75),(.8,.95),(-1.2,.95),(-1.4,.75),(-1.4,.15)]),I(T+.004),rep('circle(d: 3.4 mm)',[(.7,.6),(-1.1,.6)]),I(T+.25),rep('circle(d: 2.6 mm)',[(.7,.6),(-1.1,.6)])),(SEAT,bed((0,0,0),(0,0,-1),(1,0,0))))
def link(f,title,t,dots,col):
    part(f,title,['material "TPU 95A" (density: 1210 kg/m3)','color "%s"'%col,'made by print(walls: 4, infill: 100, supports: false)','or made by print(process: "SLS"), material "TPU 95A" (density: 1210 kg/m3)'],'''  // why: a soft hook that bends open and lets the cord go when somebody pulls or runs into it. Meant to open below 22 N (5 lb)
  // why: TPU differs from spool to spool, so staff hang weights on it first. %s mm thick
  sketch side on yz(-5 mm) {
    ring = circle(d: 0.56 inch)
    hook = stroke([0, -5.5 mm], line([16 mm, -5.5 mm]), arc([16 mm, 5.5 mm], through: [21.5 mm, 0]), line([12.5 mm, 5.5 mm]), width: %s mm)
    bore = circle(d: 0.315 inch)
    marks = repeat(circle(d: 1.2 mm), at: [%s])
    outline = ring + hook - bore - marks
  }
  link = extrude(side, 10 mm)'''%(n(t),n(t),', '.join('[%s mm, -5.5 mm]'%n(9+2.6*q) for q in range(dots))),(HUB,bed((-5*MM,0,0),(-1,0,0),(0,1,0))))
link('cord_link','Let-go link',3.8,2,ORG)
part('motor_saddle','Motor saddle',pr(LIME),'''  // why: hugs the motor with two M3 x 12 screws, so it needs no long screws and no glue
  sketch plan on xy(-0.85 inch) {
    outside = rect(0.84 inch, 1.06 inch, center: [-0.42 inch, 0], corner: 0.06 inch)
    ears = rect(0.42 inch, 1.52 inch, center: [-0.21 inch, 0], corner: 0.06 inch)
    inside = rect(0.95 inch, 0.89 inch, center: [-0.275 inch, 0])
    outline = outside + ears - inside
  }
  saddle = extrude(plan, 0.5 inch)
  sketch mount_plan on yz { mounts = circle(d: 2.6 mm, center: [-0.62 inch, -0.6 inch]) + circle(d: 2.6 mm, center: [0.62 inch, -0.6 inch]) }
  mounts = cut(mount_plan, depth: 0.38 inch)''',(HUB,))
k.use('roof','cable_roof');k.frame('glide_spot',(0,0,0),(0,1,0),(1,0,0))
k.j.append('  // The whole car slides on the cord, and both pulleys roll with it\n  joint glide = prismatic(glide_spot, roof.glide, same_way: true, limit: -1.8..1.8 inch)')
k.group='roof.seat'
k.sides('cable_side',.95,.95+T);k.fix('floor','cable_floor');k.fix('hanger','cable_hanger')
for y,nm in((-1.6,'standoff_1'),(1.6,'standoff_2')): k.spacer(nm,y,2.165,.95,1.075)  # why: low, so the battery box lifts out over them
k.fix('batteries','battery_box',at=(.05,0,2.225)) if 0 else None
k.fix('batteries','battery_box',at=(.08,0,2.1+T));k.fix('battery_strap','battery_strap',at=(.08,0,2.1+T));k.fit.append('  fit hold_batteries = pinched(batteries, battery_strap, by: 0.45 mm)')
clips(k,(CX,0,3.6+T),(0,1,0))
k.fix('motor','gear_motor',at=(-.41,-.6,6.44),z=(1,0,0),x=(0,1,0),fr='hub');k.fix('motor_saddle','motor_saddle',at=(-.41,-.6,6.44),z=(1,0,0),x=(0,1,0),fr='hub')
for nm,y in(('drive',-.6),('idler',.6)):
    k.use(nm+'_pulley','drive_pulley' if nm=='drive' else 'free_pulley');k.j.append('  joint %s = revolute(roof.seat, %s_pulley.hub, same_way: true, follows: glide, per_turn: -2.513 inch, offset_a: %s)'%(nm if nm=='drive' else 'idler_turn',nm,pl((1,0,0),(0,1,0),(0,y,6.44))))
_X=((1,0,0),(0,1,0))
k.pin('idler_pin',.48,.08,'roof.seat',_X+((-.41+T,.6,6.44),),((-1,0,0),(0,1,0),(-.41,.6,6.44)))
k.fix('motor_shaft','motor_shaft',fr='hub',parent='drive_pulley.hub',off=pl((0,0,1),(1,0,0),(0,0,-.41)));k.fit.append('  fit shaft_grip = pinched(motor_shaft, drive_pulley, by: 0.1 mm)')
for y_ in(-1.22,.02): k.screw((-.41+T,y_,5.84),(1,0,0),'motor_saddle')
# why: clear of the motor above. These rest on the roof so the hanger can't drop, and their closed ends cover the screw tips
for y_,nm_ in((.65,'back'),(.05,'middle')): k.pin('stop_pin_'+nm_,.265,.11,'roof.seat',((-1,0,0),(0,1,0),(-.41,y_,3.97+E)),((1,0,0),(0,1,0),(-.41+T,y_,3.97+E)))
k.group=None
k.fix('cord','cord',at=(0,0,6))
fuse_at=(.2,1.5,3.6+T);k.group='roof.seat';fuse(k,*fuse_at);k.group=None
# the towers: the cord ties on at the front, and hooks on the link at the back
k.fix('stand_front','cable_tower',at=(.035,-4.3,TZ));k.fix('shoe_front','tower_shoe',at=(.035,-4.3,TZ))
k.fix('stand_back','cable_tower',at=(-.2,4.3,TZ),x=(-1,0,0));k.fix('shoe_back','tower_shoe',at=(-.2,4.3,TZ),x=(-1,0,0))
for u in(.7,-1.1): k.screw((.035-.16,-4.3+u,TZ+.6),(-1,0,0),'shoe_front')
for u in(.7,-1.1): k.screw((-.2+.16,4.3-u,TZ+.6),(1,0,0),'shoe_back')
k.pin('link_pin',.41,.08,None,((1,0,0),(0,1,0),(-.2,4.45,6)),((-1,0,0),(0,1,0),(-.2-T,4.45,6)))
k.fix('cord_link','cord_link',at=(0,4.45,6),z=(1,0,0),x=(0,-1,0),fr='hub')
k.write()
