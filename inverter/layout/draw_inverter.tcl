# =====================================================================
#  CMOS inverter - hand-drawn layout in Magic (SKY130), as a Tcl script
#  Wn = 1.0 um, Wp = 2.0 um, L = 0.15 um.  All coordinates in microns.
#  Each "box x1 y1 x2 y2" + "paint <layer>" = one rectangle you could
#  draw by hand with the mouse (left/right click + middle click on layer).
# =====================================================================
drc off
load inverter -silent
snap internal
proc r {x1 y1 x2 y2 layer} {
    box ${x1}um ${y1}um ${x2}um ${y2}um
    paint $layer
}

# ---------- NMOS (bottom), diffusion 1.0 um tall ----------
r -0.60  0.00  0.75  1.00  ndiff
# ---------- PMOS (top), diffusion 2.0 um tall, inside nwell ----------
r -0.78  1.82  0.93  4.38  nwell
r -0.60  2.00  0.75  4.00  pdiff

# ---------- Gate poly: one vertical strip shared by both FETs ----------
# poly over ndiff -> Magic makes it "nmos", over pdiff -> "pmos"
r  0.00 -0.13  0.15  4.13  poly
# poly stub to the left for the input contact (between the two FETs)
r -0.85  1.29  0.15  1.71  poly
r -0.78  1.415 -0.61 1.585 pcontact

# ---------- Source/drain contacts (Magic auto-arrays the licon cuts) ----
r -0.42  0.06 -0.25  0.94  ndc     ;# NMOS source
r  0.40  0.06  0.57  0.94  ndc     ;# NMOS drain
r -0.42  2.06 -0.25  3.94  pdc     ;# PMOS source
r  0.40  2.06  0.57  3.94  pdc     ;# PMOS drain

# ---------- Local interconnect (li1) ----------
r  0.40 -0.02  0.57  4.02  li      ;# output: ties both drains -> Y
r -0.42 -0.90 -0.25  1.02  li      ;# NMOS source down to VSS rail
r -0.42  1.98 -0.25  5.00  li      ;# PMOS source up to VDD rail
r -0.95  1.33 -0.60  1.67  li      ;# input pad A

# ---------- Body taps ----------
# p-substrate tap under the VSS rail
r -0.60 -0.83  0.75 -0.47  psubdiff
r -0.45 -0.735 0.60 -0.565 psc
# n-well tap under the VDD rail (inside the nwell)
r -0.60  4.47  0.75  4.83  nsubdiff
r -0.45  4.565 0.60  4.735 nsc
r -0.78  4.29  0.93  5.01  nwell

# ---------- Power rails: li + metal1, joined by mcon ----------
r -1.00 -0.90  1.15 -0.40  li
r -1.00 -0.90  1.15 -0.40  metal1
r -0.80 -0.735 0.95 -0.565 mcon
r -1.00  4.40  1.15  4.90  li
r -1.00  4.40  1.15  4.90  metal1
r -0.80  4.565 0.95  4.735 mcon

# ---------- Labels (ports) - these names are what LVS matches ----------
proc lab {x y name layer} { box ${x}um ${y}um ${x}um ${y}um; label $name c $layer }
lab -0.90  1.50 A    li
lab  0.485 2.00 Y    li
lab  0.00  4.65 VPWR metal1
lab  0.00 -0.65 VGND metal1
# make labels ports so the extracted netlist is a proper .subckt
foreach {n i} {A 1 Y 2 VPWR 3 VGND 4} {
    select clear; findlabel $n; port make $i
}

select clear
drc on
drc check
drc catchup
puts "DRC error count: [drc list count total]"
puts [drc listall why]
save inverter
quit -noprompt
