"""5-transistor OTA layout, SKY130. Three rows, all L = 1 um, same column pitch (1.48 um):

   VPWR rail (li+met1) + n-well tap
   PMOS load row  (in n-well):  D  M3 M4 M4 M3  D     W = 2 um/finger
       regions: r0=VPWR r1=n1 r2=VPWR r3=VOUT r4=VPWR r5=n1 r6=VPWR ; gates M3/M4 = n1 ; dummies -> VPWR
   ---- n1 bus (met1), VOUT pin (met1), VINN pin ----
   NMOS input pair row:         D  M1 M2 M2 M1  D     W = 5 um/finger  (common-centroid ABBA)
       regions: r0=tail r1=n1 r2=tail r3=VOUT r4=tail r5=n1 r6=tail ; M1 = VINP, M2 = VINN ; dummies -> tail
   ---- VINP pin, tail bus (met1), VBIAS pin ----
   NMOS tail row (2 columns right):  D M5 M5 D        W = 6 um/finger
       regions: r0=VGND r1=VGND r2=tail r3=VGND r4=VGND ; M5 = VBIAS ; dummies -> VGND
   VGND rail (li+met1) + p-substrate tap

n1 (r1, r5) and VOUT (r3) are single vertical li1 straps running from the pair row straight up into the PMOS row,
because both rows use the same column pitch -> short, symmetric, no vias on the signal path.
Run:  python3 gen_ota5t.py > draw_ota5t.tcl"""
import sys; sys.path.insert(0, "../../scripts")
from laygen import Layout, Row, mcon, pcon, CON, REG

L = 1.0
lay = Layout("ota5t")
y5, yP = 0.0, 8.6                 # bottom of tail row / input-pair row
WP, W5, WL = 5.0, 6.0, 2.0
T = yP + WP                       # top of input-pair diffusion
yM = T + 3.0                      # bottom of PMOS diffusion
R = yM + WL + 0.8                 # bottom of VPWR rail

pair = Row(lay, 0, yP, WP, L, 6, "ndiff", "ndc")
X1, X2 = -0.6, pair.width + 0.6
m5 = Row(lay, REG + L, y5, W5, L, 4, "ndiff", "ndc")     # shifted one column right
pm = Row(lay, 0, yM, WL, L, 6, "pdiff", "pdc")

def met1_h(x1, x2, ylo, yhi): lay.r(x1, ylo, x2, yhi, "metal1")

# ---------------- VGND rail + substrate tap ----------------
lay.comment("VGND rail")
lay.r(X1 - 1.1, -2.2, X2 + 1.1, -0.8, "li"); met1_h(X1 - 1.1, X2 + 1.1, -2.2, -0.8)
lay.r(X1 + 0.2, -1.545, X2 - 0.2, -1.375, "mcon")
lay.r(0, -2.1, pair.width, -1.7, "psubdiff"); lay.r(0.2, -1.985, pair.width - 0.2, -1.815, "psc")
# side p-taps up to the input pair: latch-up rule LU.2 (every n-diff within 15 um of a p-tap)
for xl in (-1.45, pair.width + 0.95):
    lay.r(xl, -2.1, xl + 0.5, T, "psubdiff")
    lay.r(xl + 0.165, -1.9, xl + 0.335, T - 0.2, "psc")
    lay.r(xl + 0.165, -2.2, xl + 0.335, T - 0.12, "li")

# ---------------- tail row M5 ----------------
lay.comment("M5 tail current source")
for k in (0, 1, 3, 4):
    m5.strap(k, ylo=-1.0)                                   # VGND
for k in (0, 3):                                            # dummies: gate -> VGND
    m5.gate(k, ylo=-1.25); pcon(lay, m5.gx(k) + L/2 - CON/2, -1.05)
vb_lo, vb_hi = y5 + W5 + 0.35, y5 + W5 + 0.70
for k in (1, 2):
    m5.gate(k, yhi=vb_hi)
lay.r(m5.cx(1) - 0.08, vb_lo, m5.gx(2) + L, vb_hi, "poly")  # VBIAS poly bar
ym = (vb_lo + vb_hi) / 2
pcon(lay, m5.cx(1), ym); mcon(lay, m5.cx(1), ym)
met1_h(X1, m5.cx(1) + CON + 0.06, ym - 0.15, ym + 0.15)     # VBIAS pin stub
lay.label(X1 + 0.2, ym, "VBIAS", "metal1")

# ---------------- tail bus ----------------
tb = (7.2, 7.6); tm = sum(tb) / 2
met1_h(pair.cx(0) - 0.06, pair.cx(6) + CON + 0.06, *tb)
m5.strap(2, yhi=tb[1] - 0.1); mcon(lay, m5.cx(2), tm)              # M5 drain up to tail bus
for k in (0, 2, 4, 6):
    pair.strap(k, ylo=tb[0]); mcon(lay, pair.cx(k), tm)     # pair sources down to tail bus

# ---------------- input pair ----------------
lay.comment("input pair M1/M2 (ABBA) + dummies")
vp_lo, vp_hi = yP - 0.69, yP - 0.34                         # VINP bar below the row (>=0.21 from M2 endcaps)
vn_lo, vn_hi = T + 0.35, T + 0.70                           # VINN bar above the row
for k in (1, 4):
    pair.gate(k, ylo=vp_lo)
for k in (2, 3):
    pair.gate(k, yhi=vn_hi)
lay.r(pair.gx(1), vp_lo, pair.gx(4) + L, vp_hi, "poly")
yv = (vp_lo + vp_hi) / 2
pcon(lay, pair.cx(3), yv); mcon(lay, pair.cx(3), yv)        # r3 column is free below the row
met1_h(X1, pair.cx(3) + CON + 0.06, yv - 0.15, yv + 0.15)
lay.label(X1 + 0.2, yv, "VINP", "metal1")
lay.r(pair.cx(2) - 0.08, vn_lo, pair.gx(3) + L, vn_hi, "poly")
yn = (vn_lo + vn_hi) / 2
pcon(lay, pair.cx(2), yn); mcon(lay, pair.cx(2), yn)        # r2 column is free above the row
met1_h(X1, pair.cx(2) + CON + 0.06, yn - 0.15, yn + 0.15)
lay.label(X1 + 0.2, yn, "VINN", "metal1")
for k in (0, 5):                                            # dummies: gate -> tail
    pair.gate(k, ylo=tb[0] - 0.05)
    x = pair.gx(k) + L/2 - CON/2
    pcon(lay, x, tm); mcon(lay, x, tm)

# ---------------- n1 / VOUT straps (pair -> PMOS) ----------------
for k in (1, 3, 5):
    pair.strap(k, yhi=yM + WL + 0.02)
n1b = (T + 1.0, T + 1.4)
met1_h(pair.cx(1) - 0.06, pair.cx(5) + CON + 0.06, *n1b)
for k in (1, 5):
    mcon(lay, pair.cx(k), sum(n1b) / 2)
vo = (T + 1.7, T + 2.0)
mcon(lay, pair.cx(3), sum(vo) / 2); met1_h(pair.cx(3) - 0.06, X2, *vo)
lay.label(X2 - 0.2, sum(vo) / 2, "VOUT", "metal1")

# ---------------- PMOS load ----------------
lay.comment("PMOS mirror load M3/M4 + dummies, n-well")
lay.r(-0.3, yM - 0.75, pm.width + 0.3, R + 1.5, "nwell")
pg_lo, pg_hi = yM - 0.55, yM - 0.20
for k in (1, 2, 3, 4):
    pm.gate(k, ylo=pg_lo)
lay.r(pm.gx(1), pg_lo, pm.gx(4) + L, pg_hi, "poly")
yg = (pg_lo + pg_hi) / 2
pcon(lay, pm.cx(2), yg)                                     # gate contact in free r2 column ...
lay.r(pm.cx(1), yg - 0.165, pm.cx(2) + CON, yg + 0.165, "li")   # ... li jog to the n1 strap (diode M3)
for k in (0, 5):                                            # dummies: gate -> VPWR
    pm.gate(k, yhi=R + 0.45); pcon(lay, pm.gx(k) + L/2 - CON/2, R + 0.25)
for k in (0, 2, 4, 6):
    pm.strap(k, yhi=R + 0.2)

# ---------------- VPWR rail + n-well tap ----------------
lay.comment("VPWR rail")
lay.r(X1, R, X2, R + 1.4, "li"); met1_h(X1, X2, R, R + 1.4)
lay.r(X1 + 0.2, R + 0.575, X2 - 0.2, R + 0.745, "mcon")
lay.r(0, R + 0.9, pm.width, R + 1.3, "nsubdiff"); lay.r(0.2, R + 1.015, pm.width - 0.2, R + 1.185, "nsc")

lay.label(X1 + 0.2, R + 0.7, "VPWR", "metal1")
# internal (non-port) labels: give the internal nets readable names in the LVS/PEX netlists
lay.label(pair.cx(0) + 0.3, tm, "tail", "metal1")
lay.label(pair.cx(1) + 0.6, sum(n1b) / 2, "n1", "metal1")
lay.label(X1 + 0.2, -1.5, "VGND", "metal1")
print(lay.tcl(["VINP", "VINN", "VOUT", "VBIAS", "VPWR", "VGND"]))
