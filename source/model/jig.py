# The staff tool that cuts 25 mm lengths of PTFE tube. Sizes here are in mm
def jp(f,title,head,body,frames=()):
    files[f+'.part']='partdown 3\npart "%s" {\n%s\n%s\n%s\n}\n'%(title,'\n'.join('  '+h for h in head),body.strip('\n'),'\n'.join((SEAT,)+tuple(frames)))
JP=['material "PLA"','color "%s"','made by print(walls: 4, infill: 30, supports: false)','or made by print(process: "SLS"), material "PA12"']
def jc(c): return [h%c if '%s' in h else h for h in JP]
jp('jig_base','Tube cutter base',jc('#e9e4d8'),'''
  // The tube goes in at the left. The blade drops down the slot, so it stays inside
  sketch plan on xy { block = rect(60 mm, 76 mm, center: [-5 mm, 0], corner: 4 mm) }
  block = extrude(plan, 50 mm)
  sketch room_plan on xy(50 mm) { room = rect(15.6 mm, 68 mm, center: [-0.8 mm, 0]) }
  room = cut(room_plan, depth: 36 mm)
  sketch slit_plan on xy(14 mm) { slit = rect(1 mm, 66 mm) }
  slit = cut(slit_plan, depth: 12 mm)
  // why: the gate closes this hole 25 mm from the blade, and a finger doesn't fit in it
  sketch tube_plan on yz { channel = circle(d: 4.3 mm, center: [0, 9 mm]) }
  channel = cut(tube_plan)
  sketch gate_plan on yz(25 mm) { gate_hole = circle(d: 2.6 mm, center: [14 mm, 20 mm]) }
  gate_hole = cut(gate_plan, depth: 10 mm)
  // One M3 x 12 screw here keeps the slider from lifting out
  sketch stop_plan on xz(38 mm) { stop_hole = circle(d: 2.6 mm, center: [-4.3 mm, 40 mm]) }
  stop_hole = cut(stop_plan, depth: 6 mm)
''')
jp('jig_slider','Tube cutter slider',jc('#e07b28'),'''
  // Press the wide top. The blade is clamped to the flat side
  sketch lower_plan on xy(14 mm) { lower = rect(8 mm, 67.4 mm, center: [-4.3 mm, 0]) }
  lower = extrude(lower_plan, 50 mm)
  // why: the back of the blade pushes on this 0.5 mm ledge, so the screws don't take the force
  sketch ledge_plan on xy(22 mm) { ledge = rect(1.5 mm, 67.4 mm, center: [-0.55 mm, 0]) }
  ledge = extrude(ledge_plan, 42 mm)
  sketch top_plan on xy(64 mm) { top = rect(28 mm, 72 mm, center: [-0.8 mm, 0], corner: 6 mm) }
  grip = extrude(top_plan, 7 mm)
  soft = chamfer(edges(grip.end, grip.sides), 2 mm)
  // The stop screw rides in this slot, for 10 mm of travel
  sketch slot_plan on xz(33.7 mm) { slot = slot(from: [-4.3 mm, 30 mm], to: [-4.3 mm, 40 mm], width: 3.6 mm) }
  slot = cut(slot_plan, depth: 9.5 mm)
  sketch mount_plan on yz(0.2 mm) { mounts = circle(d: 2.6 mm, center: [-20 mm, 29 mm]) + circle(d: 2.6 mm, center: [20 mm, 29 mm]) }
  mounts = cut(mount_plan, depth: 8 mm)
''',('  // Printed upside down, on its wide top\n  frame print_bed = place(origin: [0, 0, 71 mm], z: [0, 0, 1], x: [1, 0, 0])',))
jp('jig_clamp','Blade clamp',jc('#e07b28'),'''
  // Two screws pull this against the blade
  sketch plan on yz(0.3 mm) {
    plate = rect(56 mm, 21 mm, center: [0, 25.5 mm], corner: 2 mm)
    holes = circle(d: 3.4 mm, center: [-20 mm, 29 mm]) + circle(d: 3.4 mm, center: [20 mm, 29 mm])
    outline = plate - holes
  }
  plate = extrude(plan, 4 mm)
''',('  frame print_bed = place(origin: [0.3 mm, 0, 25 mm], z: [-1, 0, 0], x: [0, 1, 0])',))
jp('jig_gate','Tube cutter gate',jc('#e07b28'),'''
  // Closed, it stops the tube at 25 mm. Swing it up and the next push drops the piece out
  sketch plan on yz {
    arm = slot(from: [0, 0], to: [-14 mm, -11 mm], width: 12 mm)
    pivot = circle(d: 3.4 mm)
    outline = arm - pivot
  }
  arm = extrude(plan, 4 mm)
''',(HUB,))
jp('utility_blade','Utility blade',['material "Steel"','color "#aeb6bd"','bought','designation "Standard two-notch utility knife blade, 61 x 19 x 0.6 mm"'],'''
  // rough: the common trapezoid blade, with its edge down
  sketch plan on yz(-0.3 mm) { blade = polygon([[-30.5 mm, 3 mm], [30.5 mm, 3 mm], [17 mm, 22 mm], [-17 mm, 22 mm]]) }
  blade = extrude(plan, 0.6 mm)
''')
jp('ptfe_stock','PTFE tube, uncut',['material "PTFE" (density: 2200 kg/m3)','color "#f6f8fa"','bought','designation "3D printer PTFE tube, 3 mm ID x 4 mm OD"'],'''
  // The end of the long tube, pushed in up to the blade
  sketch end on yz(-90 mm) {
    outside = circle(d: 4 mm, center: [0, 9 mm])
    inside = circle(d: 3.1 mm, center: [0, 9 mm])
    ring = outside - inside
  }
  tube = extrude(end, 115 mm)
''')
def _p(o,z='[0, 0, 1]',x='[1, 0, 0]'): return 'place(origin: [%s], z: %s, x: %s)'%(', '.join('%s mm'%v if v else '0' for v in o),z,x)
_u=['jig_base','jig_slider','jig_clamp','jig_gate','utility_blade','ptfe_stock'];_n=['base','slider','clamp','gate','blade','tube']
files['ptfe_jig.asm']='''partdown 3
assembly "PTFE tube cutter" {
%s
%s

  // A staff tool, not part of any kit
  frame kit = %s
  frame middle = %s
  frame gate_spot = %s
  frame screw_1_spot = %s
  frame screw_2_spot = %s
  joint base_fix = fixed(kit, base.seat, same_way: true)
  // Drawn lifted. Press down to cut
  joint press = prismatic(kit, slider.seat, same_way: true, limit: 0..10 mm, at: 10 mm)
  joint clamp_fix = fixed(slider.seat, clamp.seat, same_way: true)
  joint blade_fix = fixed(slider.seat, blade.seat, same_way: true)
  joint tube_fix = fixed(kit, tube.seat, same_way: true)
  joint gate_turn = revolute(gate_spot, gate.hub, same_way: true, limit: 0..90 deg)
  joint screw_1_fix = fixed(screw_1_spot, screw_1.seat, same_way: true)
  joint screw_2_fix = fixed(screw_2_spot, screw_2.seat, same_way: true)
  joint screw_3_fix = fixed(slider.seat, screw_3.seat, same_way: true, offset_a: %s)
  joint screw_4_fix = fixed(slider.seat, screw_4.seat, same_way: true, offset_a: %s)
  fit thread_1 = threaded(screw_1, base)
  fit thread_2 = threaded(screw_2, base)
  fit thread_3 = threaded(screw_3, slider)
  fit thread_4 = threaded(screw_4, slider)
}
'''%('\n'.join('  use %s = part("%s.part")'%(a,b) for a,b in zip(_n,_u)),'\n'.join('  use screw_%d = part("m3_screw.part")'%i for i in(1,2,3,4)),_p((0,0,0)),_p((0,0,0)),
 _p((25,14,20),'[1, 0, 0]','[0, 1, 0]'),_p((29,14,20),'[1, 0, 0]','[0, 1, 0]'),_p((-4.3,-38,40),'[0, -1, 0]'),
 _p((4.3,-20,29),'[1, 0, 0]','[0, 1, 0]'),_p((4.3,20,29),'[1, 0, 0]','[0, 1, 0]'))
