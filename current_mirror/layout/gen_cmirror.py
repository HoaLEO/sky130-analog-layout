"""Current mirror 1:1, NMOS, W=2um x 2 fingers per device, L=1um.
Finger order (interdigitated, 1-D common centroid):   D  A  B  B  A  D
Diffusion regions:  r0=VGND r1=IREF r2=VGND r3=IOUT r4=VGND r5=IREF r6=VGND
  A fingers: g1 (r1|r2), g4 (r4|r5)  -> drain IREF, source VGND, gate IREF (diode)
  B fingers: g2 (r2|r3), g3 (r3|r4)  -> drain IOUT, source VGND, gate IREF
  dummies  : g0, g5, gate tied to VGND (always off)
Run:  python3 gen_cmirror.py > draw_cmirror.tcl ; magic -dnull -noconsole -rcfile ... draw_cmirror.tcl"""
import sys; sys.path.insert(0, "../../scripts")
from laygen import Layout, Row, mcon, pcon, CON

W, L = 2.0, 1.0
lay = Layout("cmirror")
row = Row(lay, 0, 0, W, L, 6, "ndiff", "ndc")
X1, X2 = -0.4, row.width + 0.4                # extent of rails/buses

lay.comment("gate poly: A/B gates go up to a common poly bar; dummies go down to VGND")
bar_lo, bar_hi = W + 0.35, W + 0.70
for k in (1, 2, 3, 4):
    row.gate(k, yhi=bar_hi)
lay.r(row.cx(1) - 0.08, bar_lo, row.gx(4) + L, bar_hi, "poly")    # bar, reaches into r1 column
pcon(lay, row.cx(1), (bar_lo + bar_hi) / 2)                         # diode connection: gate -> IREF strap
for k in (0, 5):
    row.gate(k, ylo=-1.25)
    pcon(lay, row.gx(k) + L / 2 - CON / 2, -1.05)                   # dummy gate -> VGND rail

lay.comment("VGND rail (li + met1) with p-substrate tap underneath")
lay.r(X1, -2.2, X2, -0.8, "li"); lay.r(X1, -2.2, X2, -0.8, "metal1")
lay.r(X1 + 0.2, -1.545, X2 - 0.2, -1.375, "mcon")
lay.r(0, -2.1, row.width, -1.7, "psubdiff")
lay.r(0.2, -1.985, row.width - 0.2, -1.815, "psc")
for k in (0, 2, 4, 6):
    row.strap(k, ylo=-1.0)                                          # sources down into the rail

lay.comment("IREF and IOUT buses (met1)")
iref = (W + 1.2, W + 1.6); iout = (W + 2.0, W + 2.4)
lay.r(X1, iref[0], X2, iref[1], "metal1")
lay.r(X1, iout[0], X2, iout[1], "metal1")
for k in (1, 5):
    row.strap(k, yhi=iref[1]); mcon(lay, row.cx(k), sum(iref) / 2)
row.strap(3, yhi=iout[1]); mcon(lay, row.cx(3), sum(iout) / 2)

lay.label(X1 + 0.3, sum(iref) / 2, "IREF", "metal1")
lay.label(X1 + 0.3, sum(iout) / 2, "IOUT", "metal1")
lay.label(X1 + 0.3, -1.0, "VGND", "metal1")
print(lay.tcl(["IREF", "IOUT", "VGND"]))
