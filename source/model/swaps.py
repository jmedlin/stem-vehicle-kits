# Swap parts: optional extras for experiments, printed or laser cut only. Each kit's own parts, screws and rods stay as they are.
# SWAPS[kit] = [(name in the swap set, file, count, how it lies on the table)], FITTED[name] = the kit's assembly with that swap on it
SWAPS={};FITTED={}
def out(f,*subs):
    t=files[f]
    for a,b in subs:
        assert a in t,(f,a);t=t.replace(a,b)
    return t
def fitted(name,kit,*subs,add=''):
    t=out(kit+'.asm',*subs)
    if add: t=t.rstrip()[:-1]+add+'\n}\n'
    FITTED[name+'.asm']=t
FLAT=((0,0,1),(1,0,0)); LIE=((0,0,1),(1,0,0))
# ---- 1 dragster
rod_wheel('drag_small_rim','Small dragster rim',1.8,.5,CREAM,5,hub=.44,groove=.05)
tyre('drag_small_tire','Small dragster tire',2.2,1.8,.5,22,.14)
files['drag_smooth_tire.part']=re.sub(r'    lugs = .*\n','',out('drag_tire.part',('part "Dragster TPU tire"','part "Smooth dragster tire"'),('band + lugs - bore','band - bore'),('circle(d: 2.9 inch)','circle(d: 3 inch)')))
SWAPS['dragster']=[('small_rim_1','drag_small_rim',(-3.1,.0,.25),'hub'),('small_rim_2','drag_small_rim',(-3.1,-2.0,.25),'hub'),('small_tire_1','drag_small_tire',(-.95,.0,.25),'hub'),('small_tire_2','drag_small_tire',(-.95,-2.3,.25),'hub'),('smooth_tire_1','drag_smooth_tire',(1.75,-.0,.25),'hub'),('smooth_tire_2','drag_smooth_tire',(1.75,-.0,.77),'hub')]
fitted('dragster_small','dragster',('drag_rear_wheel.part','drag_small_rim.part'),('drag_tire.part','drag_small_tire.part'))
fitted('dragster_smooth','dragster',('drag_tire.part','drag_smooth_tire.part'))
# ---- 2 sail car
def hard_sail(f,title,why,holes):
    part(f,title,['material "PLA"','color "%s"'%SKY,'made by print(walls: 2, infill: 100, supports: false)','or made by print(process: "SLS"), material "PA12"'],'''  // why: %s
  sketch curve on xy(2.88 inch) {
    curve = stroke([-2.2 inch, -0.66 inch], arc([2.2 inch, -0.66 inch], through: [0, -1.6 inch]), width: 0.8 mm)
  }
  sail = extrude(curve, 2.7 inch)
  // Round top corners, for small hands
  sketch trim_plan on xz(3 inch) {
    around = rect(6 inch, 4 inch, center: [0, 4.23 inch])
    keep = %s
    trim = around - keep
  }
  trim = cut(trim_plan)
  // The yards go through the same kind of holes as in the card sail
  sketch yard_plan on yz { yard_holes = circle(d: 0.21 inch, center: [-0.82 inch, 3.25 inch]) + circle(d: 0.21 inch, center: [-0.82 inch, 5.21 inch]) }
  yard_holes = cut(yard_plan)%s'''%(why,poly([(-2.3,2.7),(2.3,2.7),(2.3,5.58),(-2.3,5.58)],[0,0,.3,.3]),holes))
hard_sail('sail_small','Small sail','half as tall as the card sail, so it catches about half the wind','')
hard_sail('sail_holes','Sail with holes','the same outline as the small sail, but a quarter of it is open','''
  sketch hole_plan on xz(3 inch) { wind_holes = repeat(circle(d: 0.5 inch), at: [%s]) }
  wind_holes = cut(hole_plan)'''%', '.join(P(x,z) for x in(-1.3,-.65,0,.65,1.3) for z in(3.6,4.23,4.86)))
SWAPS['sail_car']=[('small_sail','sail_small',(-2.4,.9,-2.88),'seat'),('sail_with_holes','sail_holes',(2.4,.9,-2.88),'seat')]
_hi=[('  frame high_%s_spot = place(origin: [%s, %s, %s]'%(a,x,y,I(8+E)),'  frame high_%s_spot = place(origin: [%s, %s, %s]'%(a,x,y,I(5.21+E))) for a,x,y in(('cap_right','2.3 inch','-0.82 inch'),('cap_left','-2.3 inch','-0.82 inch'),('clip','0','-0.57 inch'),('yard','0','-0.82 inch'))]
fitted('sail_car_small','sail_car',('sail.part','sail_small.part'),*_hi);fitted('sail_car_holes','sail_car',('sail.part','sail_holes.part'),*_hi)
# ---- 3 locomotive
rod_wheel('loco_short_wheel','Short-crank wheel',1.5,HUBL,YEL,5,pin=.25)
SWAPS['locomotive']=[('short_wheel_%d'%(i+1),'loco_short_wheel',((i%3-1)*1.8,-1.8*(i//3),HUBL/2),'hub') for i in range(6)]
fitted('locomotive_short','locomotive',('loco_wheel.part','loco_short_wheel.part'))
# ---- 4 helicopter: 24 teeth drive 12. The cones still meet at the axle, so the kit's own plates and sides fit
files['heli_big_gear.part']=out('heli_drive_gear.part',('part "Axle gear"','part "24-tooth axle gear"'),('color "%s"'%PURPLE,'color "%s"'%YEL),('// Two of these mesh at a right angle. The points of both cones meet at the axle','// why: 24 teeth here turn 12 teeth on the shaft, so the blades go round twice for each turn of the wheels'),
 ('yz(0.32 inch) { teeth = gear(16, module: 0.04 inch, cone: 45 deg','yz(0.16 inch) { teeth = gear(24, module: 0.02667 inch, pressure_angle: 25 deg, cone: 63.435 deg'),('yz(0.5 inch) { teeth = gear(16, module: 0.0625 inch, cone: 45 deg, backlash: 0.0125 inch','yz(0.25 inch) { teeth = gear(24, module: 0.04167 inch, pressure_angle: 25 deg, cone: 63.435 deg, backlash: 0.0125 inch'),('extrude(hub_plan, 0.9 inch)','extrude(hub_plan, 0.992 inch)'),
 ('gear = loft([small, large])','gear = loft([small, large])\n  // why: blunt tips, with no thin sharp edge\n  sketch trim_plan on yz {\n    around = circle(d: 3 inch)\n    keep = circle(d: 1.08 inch)\n    trim = around - keep\n  }\n  trim = cut(trim_plan)\n  // why: a wide foot to print on. A 45 degree cone joins it to the teeth, so they need no supports, and it stays clear of the small gear\n  sketch back_plan on xy { back = %s }\n  back = cut(back_plan, axis: x)\n  sketch foot_plan on xy { section = %s }\n  foot = revolve(foot_plan, axis: x)'%(poly([(.26,.445),(.26,.7),(.005,.7)]),poly([(.2,.03),(.2,.3),(.25,.43),(.4,.28),(.5,.28),(.5,.03)]))))
files['heli_big_gear.part']=files['heli_big_gear.part'].rstrip()[:-1]+'  frame print_bed = place(origin: [0.5 inch, 0, 0], z: [1, 0, 0], x: [0, 1, 0])\n}\n'
files['heli_small_gear.part']=out('bevel_gear.part',('part "Bevel gear"','part "12-tooth shaft gear"'),('color "%s"'%PURPLE,'color "%s"'%YEL),('// Two of these mesh at a right angle. The points of both cones meet at the axle','// Turned by the 24-tooth gear on the axle'),
 ('sketch hub_plan on yz(0.45 inch) { boss = circle(d: 0.5 inch) }','// why: slim, so the long teeth of the big gear pass it\n  sketch hub_plan on yz(0.45 inch) { boss = circle(d: 0.29 inch) }'),('gear(16, module: 0.04 inch, cone: 45 deg','gear(12, module: 0.02667 inch, pressure_angle: 25 deg, cone: 26.565 deg'),('gear(16, module: 0.0625 inch, cone: 45 deg','gear(12, module: 0.04167 inch, pressure_angle: 25 deg, cone: 26.565 deg'))
SWAPS['helicopter']=[('big_gear','heli_big_gear',(-.7,0,.5),'hub'),('small_gear','heli_small_gear',(.7,0,-.32),'hub')]
_a=files['helicopter.asm'];_x=V((math.cos(h),math.sin(h),0));_y=V((math.cos(2*math.pi/24),math.sin(2*math.pi/24),0))
fitted('helicopter_fast','helicopter',('heli_drive_gear.part','heli_big_gear.part'),('bevel_gear.part','heli_small_gear.part'),(_x,_y),('rotor_shaft.hub, same_way: true, follows: main_axle_turn, ratio: -1','rotor_shaft.hub, same_way: true, follows: main_axle_turn, ratio: -2'))
# ---- 5 night bus: these take the place of the two headlamp rings
part('bus_glow_cap','Glow cap',tpu(CREAM),'''  // why: it grips the lamp like the ring does, and its thin round end spreads the light
  sketch half on xy { section = %s }
  cap = revolve(half, axis: x)'''%poly([(0,.095),(.1,.095),(.13,.155),(.32,.155),(.385,.09),(.385,0),(.42,0),(.42,.1),(.33,.19),(0,.19)]),(HUB,'  frame print_bed = place(origin: [0, 0, 0], z: [-1, 0, 0], x: [0, 1, 0])'))
part('bus_beam_cap','Beam cap',tpu('#33363a'),'''  // why: a long dark tube stops the light that goes sideways, so a small spot is left
  sketch half on xy { section = %s }
  cap = revolve(half, axis: x)'''%poly([(0,.095),(.1,.095),(.13,.12),(.9,.12),(.9,.19),(0,.19)]),(HUB,'  frame print_bed = place(origin: [0, 0, 0], z: [-1, 0, 0], x: [0, 1, 0])'))
SWAPS['night_bus']=[('glow_cap_1','bus_glow_cap',(-1.4,0,0),'hub'),('glow_cap_2','bus_glow_cap',(-.7,0,0),'hub'),('beam_cap_1','bus_beam_cap',(.7,0,0),'hub'),('beam_cap_2','bus_beam_cap',(1.4,0,0),'hub')]
for nm in('glow','beam'): fitted('night_bus_'+nm,'night_bus',*[('use headlamp_ring_%s = part("lamp_ring.part"'%s,'use headlamp_ring_%s = part("bus_%s_cap.part"'%(s,nm)) for s in('right','left')])
# ---- 6 dump truck: a mat that drops into the bed. Its holes sit round the four screw heads, so it can't slide out
def mat(f,title,head,why,extra=''):
    part(f,title,head,'''  // why: %s
  sketch plan on xy(1.875 inch) {
    sheet = %s
    heads = %s
    outline = sheet - heads
  }
  mat = extrude(plan, 0.08 inch)%s'''%(why,rc(-1.16,-.74,1.16,2.88,.12),rep('circle(d: 0.29 inch)',[(.35,2.34),(-.35,2.34),(0,1.5),(0,1.75)]),extra))
mat('dump_slick_mat','Slick mat',pr(CREAM),'hard, smooth plastic. Lay the shiny side from the printer bed up')
mat('dump_grip_mat','Grip mat',tpu(),'soft TPU with ridges across the way things slide','''
  sketch ridge_plan on xy(1.945 inch) { ridges = repeat(rect(2.1 inch, 0.08 inch), at: [%s]) }
  ridges = extrude(ridge_plan, 0.05 inch)'''%', '.join(P(0,y) for y in(-.55,-.3,-.05,.2,.45,.7,.95,1.2,2.0,2.65)))
SWAPS['dump_truck']=[('slick_mat','dump_slick_mat',(-.85,0,-1.875),'turn'),('grip_mat','dump_grip_mat',(2.95,0,-1.875),'turn')]
for nm in('slick','grip'): fitted('dump_truck_'+nm,'dump_truck',('  use bed_floor = ','  use %s_mat = part("dump_%s_mat.part")\n  use bed_floor = '%(nm,nm)),add='  joint %s_mat_fix = fixed(bed_floor.seat, %s_mat.seat, same_way: true%s)'%(nm,nm,', offset_a: '+pl((0,0,1),(1,0,0),(0,0,E)) if E else ''))
# ---- 7 toy tank
files['tank_smooth_tread.part']=re.sub(r'    lugs_\w+ = .*\n','',out('tank_tread.part',('part "TPU tread"','part "Smooth tread"'),(' + lugs_low + lugs_high + lugs_front + lugs_back',''),('A flexible belt printed','The same belt with no bumps, printed')))
SWAPS['tank']=[('smooth_tread_1','tank_smooth_tread',(0,-.65,.25),'side'),('smooth_tread_2','tank_smooth_tread',(0,-2.05,.25),'side')]
fitted('tank_smooth','tank',('tank_tread.part','tank_smooth_tread.part'))
# ---- 8 paddle boat: as tall as the kit's blades, so they still clear the deck and reach the water
ply('boat_small_paddle','Small paddle blade','xy',-T/2,[rc(-.4,-1.15,.4,1.15,.1)],[rc(0,-.0625,.5,.0625)],why='A little over half as wide as the kit blade',frames=(HUB,))
ply('boat_hole_paddle','Paddle blade with holes','xy',-T/2,[rc(-.7,-1.15,.7,1.15,.1)],[rc(0,-.0625,.8,.0625),rep('circle(d: 0.5 inch)',[(.35,.75),(-.35,.75),(.35,-.75),(-.35,-.75)])],why='The kit blade with a quarter of it cut away',frames=(HUB,))
SWAPS['paddle_boat']=[('small_blade_1','boat_small_paddle',(-2.4,-.3,.0625),'flat'),('small_blade_2','boat_small_paddle',(-1.4,-.3,.0625),'flat'),('hole_blade_1','boat_hole_paddle',(0,-.3,.0625),'flat'),('hole_blade_2','boat_hole_paddle',(1.6,-.3,.0625),'flat')]
fitted('paddle_boat_small','paddle_boat',('boat_paddle.part','boat_small_paddle.part'));fitted('paddle_boat_holes','paddle_boat',('boat_paddle.part','boat_hole_paddle.part'))
# ---- 9 moon rover
part('rover_lock','Lock plug',['material "TPU 95A" (density: 1210 kg/m3)','color "%s"'%YEL,'made by print(walls: 4, infill: 100, supports: false)','or made by print(process: "SLS"), material "TPU 95A" (density: 1210 kg/m3)'],'''  // why: locks the arm that swings, with no more screws. It goes in from outside, and the soft tip pops through the small hole in the body
  sketch half on xy { section = %s }
  plug = revolve(half, axis: x)'''%poly([(.15,0),(.15,.2),(.11,.24),(0,.24),(0,.154),(-T-.118,.154),(-T-.118,.06),(-2*T-.132,.06),(-2*T-.15,.077),(-2*T-.19,.077),(-2*T-.25,.04),(-2*T-.25,0)]),(HUB,'  frame print_bed = place(origin: [0.15 inch, 0, 0], z: [1, 0, 0], x: [0, 1, 0])'))
tyre('rover_tall_tire','Tall rover tire',1.8,1.2,.5,14,.13)
SWAPS['moon_rover']=[('lock_plug','rover_lock',(-3.4,-.95,.15),'down')]+[('tall_tire_%d'%(i+1),'rover_tall_tire',(-1.7+2.0*(i%3),-.0-2.0*(i//3),.25),'hub') for i in range(6)]
_r=re.search(r'  joint rocker_right_swing = .*',files['moon_rover.asm']).group(0)
fitted('moon_rover_locked','moon_rover',('  use rocker_right = ','  use lock_plug = part("rover_lock.part")\n  use rocker_right = '),(_r,'  joint rocker_right_swing = fixed(rocker_right_spot, rocker_right.hub, same_way: true)\n  joint lock_plug_fix = fixed(rocker_right.hub, lock_plug.hub, same_way: true, offset_a: %s)\n  fit lock_grip = pressed(rocker_right, lock_plug, by: 0.1 mm)'%pl((0,0,1),(1,0,0),(.52,0,T))))
fitted('moon_rover_tall','moon_rover',('rover_tire.part','rover_tall_tire.part'))
# ---- 10 cable car
_sm=[(poly([(-.27,.05),(.18,.05),(.18,.56),(.13,.56),(.04,.4),(-.02,.4),(-.17,.55),(-.2,.55),(-.2,.28),(-.27,.28)]),poly([(-.27,.05),(.18,.05),(.18,.44),(.13,.44),(.04,.28),(-.02,.28),(-.17,.43),(-.2,.43),(-.2,.24),(-.27,.24)]))]
files['small_drive_pulley.part']=out('drive_pulley.part',('part "Motor pulley"','part "Small motor pulley"'),('color "%s"'%LIME,'color "%s"'%SKY),*_sm)
files['small_free_pulley.part']=out('free_pulley.part',('part "Free pulley"','part "Small free pulley"'),('color "%s"'%LIME,'color "%s"'%SKY),*_sm)
_tp='\n'.join('  '+x for x in tpu(LIME));_pl='\n'.join('  '+x for x in pr(CREAM))
files['hard_drive_pulley.part']=out('drive_pulley.part',('part "Motor pulley"','part "Hard motor pulley"'),(_tp,_pl),('// Flexible TPU grips the cord, and the V groove keeps it on','// Hard PLA, the same size as the soft pulley'),
 ('round_bore = circle(d: 5.3 mm)\n    flats = rect(3.6 mm, 8 mm)\n    bore = round_bore & flats','round_bore = circle(d: 5.7 mm)\n    flats = rect(3.95 mm, 8 mm)\n    // why: hard plastic would crack in a tight hole, so four thin ribs crush a little and grip the shaft\n    ribs = repeat(circle(d: 0.8 mm), at: [[2.18 mm, 1.2 mm], [2.18 mm, -1.2 mm], [-2.18 mm, 1.2 mm], [-2.18 mm, -1.2 mm]])\n    room = round_bore & flats\n    bore = room - ribs'))
files['hard_free_pulley.part']=out('free_pulley.part',('part "Free pulley"','part "Hard free pulley"'),(_tp,_pl),('// Flexible TPU grips the cord, and the V groove keeps it on','// Hard PLA, the same size as the soft pulley'))
SWAPS['cable_car']=[('small_motor_pulley','small_drive_pulley',(-2.4,0,.18),'down'),('small_free_pulley','small_free_pulley',(-1.2,0,.18),'down'),('hard_motor_pulley','hard_drive_pulley',(.4,0,.18),'down'),('hard_free_pulley','hard_free_pulley',(1.9,0,.18),'down'),('soft_link','cord_link_soft',(-2.0,-1.3,.197),'hub'),('firm_link','cord_link_firm',(.2,-1.3,.197),'hub')]
link('cord_link_soft','Softer let-go link',3.3,1,YEL);link('cord_link_firm','Firmer let-go link',4.3,3,MAG)
fitted('cable_car_small','cable_car',('"drive_pulley.part"','"small_drive_pulley.part"'),('"free_pulley.part"','"small_free_pulley.part"'),('per_turn: -2.513 inch','per_turn: -1.7593 inch'),('frame glide_spot = place(origin: [0, 0, 0]','frame glide_spot = place(origin: [0, 0, -0.12 inch]'))
fitted('cable_car_hard','cable_car',('"drive_pulley.part"','"hard_drive_pulley.part"'),('"free_pulley.part"','"hard_free_pulley.part"'))
# ---- the sets, laid out loose for the table
HOW={'hub':('hub',(0,0,1),(1,0,0)),'down':('hub',(0,0,-1),(1,0,0)),'seat':('seat',(0,0,1),(1,0,0)),'turn':('seat',(0,0,1),(0,1,0)),'flat':('hub',(1,0,0),(0,1,0)),'side':('seat',(0,1,0),(0,0,1))}
for k_,L in SWAPS.items():
    u=[];fr_=[];jj_=[]
    for nm,f,at,how in L:
        s_,z,x=HOW[how];u.append('  use %s = part("%s.part")'%(nm,f));fr_.append('  frame %s_spot = %s'%(nm,pl(z,x,at)));jj_.append('  joint %s_fix = fixed(%s_spot, %s.%s, same_way: true)'%(nm,nm,nm,s_))
    files['swap_%s.asm'%k_]='partdown 3\nassembly "Swap parts for the %s" {\n  // Optional extras for experiments. They are not part of the kit\n%s\n\n  frame set = %s\n%s\n\n%s\n}\n'%(next(k.t for k in kits if k.f==k_).lower(),'\n'.join(u),pl((0,0,1),(1,0,0)),'\n'.join(fr_),'\n'.join(jj_))
_plq=None
def swap_tile():
    part('swap_tile','Swap parts tile',['material "Birch plywood" (density: 680 kg/m3)','color "%s"'%BIRCH,'made by laser then engrave','or made by cnc_router'],'''  // A tile for the display table, not part of any kit
  sketch plan on xy { tile = rect(2.6 inch, 0.5 inch, corner: 0.1 inch) }
  tile = extrude(plan, '''+I(T)+''')
  sketch words on tile.top { words = text("SWAP PARTS", height: 0.2 inch, font: bold, at: [0, -0.1 inch], align: center) }
  letters = cut(words, depth: 0.03 inch)
  color letters.floor "#7a5232"''')
swap_tile()
_fd=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../guide-generator/fitted');os.makedirs(_fd,exist_ok=True)
for f,t in FITTED.items(): open(os.path.join(_fd,f+'.txt'),'w').write(t)
