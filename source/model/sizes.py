# Every size that the fit test sets, in one place. Change a number here, then run gen.py and make the kit files again.
# All in mm. The right-hand notes name the fit test piece that finds each number.
PLY           = 3.175   # H   the real sheet, measured. Slots, tabs, cap pockets, screws and spacers all follow it
SLOT_EXTRA    = 0       # H   added to PLY for a slot in plywood. Below 0 is tighter
CAP_POCKET    = -0.1524 # F   added to PLY for the pocket in a snap cap. Below 0 grips
ROD_IN_WHEEL  = 2.9     # A   the gap between the three crush ribs that grip the 3 mm rod
SCREW_IN_PLA  = 2.6     # B   the hole that an M3 x 12 screw cuts its own thread in
SCREW_IN_TPU  = 2.6     # G   the same, in soft TPU
TUBE_IN_PRINT = 4.3     # C   the PTFE tube, in a print
TUBE_IN_WOOD  = 4.3     # I   the PTFE tube, in plywood
SYRINGE       = 13.716  # D   the pocket that pinches the 5 mL syringe
TREAD_STRETCH = 0.3     # E   how much shorter than its path the tank tread is, in percent
ROD_IN_CAP    = 2.794   # G   the hole in a soft axle end cap
MOTOR_FLATS   = 3.6     # G   the flats in the soft motor pulley
PEG_IN_WOOD   = 8.001   # J   the hole that a 7.62 mm printed pin turns in
SCREW_IN_WOOD = 3.4036  # J   the hole that an M3 screw drops through
NOODLE_TEETH  = 60.96   # K   the width between the teeth that press into a pool noodle, less 5.08 for their round ends
