# SKY130 Analog Layout Mini-Projects

Analog layouts on the open-source **SkyWater SKY130** PDK with a fully open tool flow:
**Magic** (layout, DRC, extraction) · **Netgen** (LVS) · **KLayout** (second DRC deck, viewing) · **ngspice** (pre- and post-layout simulation).
The flow mirrors the industry flow with Cadence Virtuoso + Calibre/PVS + Quantus:
**schematic → pre-layout sim → layout → DRC → LVS → parasitic extraction (PEX) → post-layout sim → compare.**

| Block | What it shows | DRC (Magic / KLayout) | LVS | Key post-layout effect |
|---|---|---|---|---|
| [CMOS inverter](inverter) | device layout, contacts, wells, taps, rails | 0 / 0 | match | tpd +23 % (¾ junction cap, ¼ wiring) |
| [Current mirror 1:1](current_mirror) | **matching**: interdigitated common-centroid `D A B B A D`, dummies, long L | 0 / 0 | match | bandwidth −12 %, DC unchanged |
| [5-transistor OTA](ota5t) | sizing + bias fix, 3-row **floorplan**, ABBA diff pair, latch-up taps | 0 / 0 | match | GBW −5 %, PM −2° |

---

## 1. CMOS inverter
Wn = 1 µm, Wp = 2 µm, L = 0.15 µm, VDD = 1.8 V, tt, Cload = 5 fF. Cell ≈ 2.2 × 5.9 µm.

<img src="inverter/docs/inverter_layout.png" width="250"> <img src="inverter/docs/sim_pre_vs_post.png" width="620">

| Metric | Pre-layout | Post-layout | Change |
|---|---|---|---|
| Switching threshold VM | 0.872 V | 0.872 V | 0 % |
| tpd = (tpHL+tpLH)/2 | 22.8 ps | 28.1 ps | +23 % |
| Avg supply current | 6.2 µA | 8.2 µA | +32 % |

Re-simulating the schematic with only the extracted source/drain areas (`ad/as/pd/ps`) gives tpd = 26.7 ps:
about **¾ of the slow-down is diffusion junction capacitance**, **¼ is wiring**.

## 2. Current mirror (matching)
NMOS 1:1, each device 2 fingers × W = 2 µm, L = 1 µm, Iref = 20 µA. Finger order **D A B B A D** on one shared diffusion
(1-D common centroid, mirrored drain orientation, dummies at both ends, p-tap under the VGND rail). Cell ≈ 10.2 × 6.6 µm.

<img src="current_mirror/docs/cmirror_layout.png" width="330"> <img src="current_mirror/docs/sim_pre_vs_post.png" width="600">

| Metric | Pre-layout | Post-layout | Change |
|---|---|---|---|
| Iout @ Vout = 0.9 V | 20.19 µA | 20.19 µA | 0 % |
| Output resistance | 622 kΩ | 622 kΩ | 0 % |
| Current-gain bandwidth f-3dB | 774 MHz | 683 MHz | −12 % |
| Iout settling (10→20 µA step, 1 %) | 830 ps | 943 ps | +14 % |

Monte-Carlo mismatch (200 runs, `tt_mm`): σ(Iout)/Iout = **2.4 %** at L = 1 µm vs **37 %** for a minimum-size copy with the same W/L (Pelgrom trend).

## 3. Five-transistor OTA
NMOS diff pair M1/M2 (W = 10 µm), PMOS mirror load M3/M4 (4 µm), tail M5 (12 µm), all L = 1 µm, Itail = 20 µA, CL = 200 fF.
The starting sizes left the tail transistor in triode (V_tail 0.16 V < VDSsat 0.18 V); widening the pair and the tail moved V_tail to 0.20 V
with VDSsat = 0.11 V. Hand calculation A0 = gm2/(gds2+gds4) = 41.97 dB vs 41.93 dB simulated.

Floorplan: three rows on the same 1.48 µm column pitch, PMOS load (ABBA) on top in an n-well, input pair (ABBA, common centroid) in the middle,
tail at the bottom; n1 and VOUT are straight li1 straps from the pair drains into the load drains. The first DRC run flagged latch-up rule
**LU.2** (n-diff > 15 µm from a p-tap), so two vertical p-tap columns were added. Cell ≈ 12.8 × 23.1 µm.

<img src="ota5t/docs/ota5t_layout.png" width="300"> <img src="ota5t/docs/sim_pre_vs_post.png" width="640">

| Metric | Pre-layout | Post-layout | Change |
|---|---|---|---|
| Open-loop gain A0 | 41.9 dB | 41.9 dB | 0 % |
| GBW | 115.2 MHz | 109.6 MHz | −4.8 % |
| Phase margin | 70.3° | 68.2° | −2.1° |
| CMRR @ 10 Hz | 64.7 dB | 64.0 dB | −0.7 dB |
| Slew rate (unity-gain buffer) | 77 V/µs | 78 V/µs | ~0 |

---

## How to run
Easiest on Windows: WSL2 + the [IIC-OSIC-TOOLS](https://github.com/iic-jku/IIC-OSIC-TOOLS) Docker image (all tools + PDK pre-installed).
```bash
export PDK_ROOT=/foss/pdks PDK=sky130A
bash scripts/flow.sh inverter inverter          # DRC -> GDS -> KLayout DRC -> LVS -> PEX -> pre/post sim
bash scripts/flow.sh current_mirror cmirror
bash scripts/flow.sh ota5t ota5t
```
Regenerate a layout from its script, e.g. `cd ota5t/layout && python3 gen_ota5t.py > draw_ota5t.tcl && magic -dnull -noconsole -rcfile $PDK_ROOT/sky130A/libs.tech/magic/sky130A.magicrc draw_ota5t.tcl`.
Open it in the GUI: `magic -rcfile $PDK_ROOT/sky130A/libs.tech/magic/sky130A.magicrc ota5t.mag`.

## Repository layout
```
scripts/            flow.sh (full check flow), drc_check / extract_lvs / extract_pex / write_gds .tcl, snapshot.py, laygen.py (rectangle helper)
<block>/schematic/  golden SPICE netlist (LVS reference + pre-layout DUT)
<block>/layout/     layout script, .mag, .gds, extracted LVS/PEX netlists, LVS report
<block>/sim/        ngspice testbenches, run_sim.sh, compare.py
<block>/docs/       layout screenshot, plots, results table
```

Tested with Magic 8.3.709, Netgen 1.5, KLayout 0.28, ngspice 42, SKY130 PDK (open_pdks bdc9412).
