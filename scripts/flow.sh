#!/usr/bin/env bash
# Full analog-layout check flow for one block:
#   DRC (Magic) -> GDS -> DRC (KLayout, optional) -> LVS (Magic extract + Netgen)
#   -> PEX (Magic) -> pre vs post-layout sim (ngspice)
# Usage:  scripts/flow.sh <block-folder> <cell-name>
#   e.g.  scripts/flow.sh inverter inverter
# Needs:  PDK_ROOT (folder that contains sky130A), magic, netgen, ngspice; klayout optional.
set -euo pipefail
BLK=${1:?block folder}; CELL=${2:?cell name}
: "${PDK_ROOT:?set PDK_ROOT, e.g. export PDK_ROOT=/foss/pdks in IIC-OSIC-TOOLS}"
ROOT=$(cd "$(dirname "$0")/.." && pwd)
SC=$ROOT/scripts
RC=$PDK_ROOT/sky130A/libs.tech/magic/sky130A.magicrc
NETGEN=${NETGEN:-$(command -v netgen || command -v netgen-lvs)}
export CELL
cd "$ROOT/$BLK/layout"
M="magic -dnull -noconsole -rcfile $RC"

echo "### 1. DRC (Magic, full rule deck)"
$M "$SC/drc_check.tcl" 2>/dev/null | sed -n '/=== DRC/,$p' | tee drc_magic.txt

echo "### 2. GDS + KLayout DRC"
$M "$SC/write_gds.tcl" >/dev/null 2>&1
if command -v klayout >/dev/null; then
  klayout -b -rd input=$CELL.gds -rd top_cell=$CELL -rd report=klayout_drc.lyrdb \
          -rd feol=true -rd beol=true -rd offgrid=true \
          -r $PDK_ROOT/sky130A/libs.tech/klayout/drc/sky130A_mr.drc >/dev/null 2>&1 || true
  echo "KLayout DRC violations: $(grep -c '<item>' klayout_drc.lyrdb || true)"
  QT_QPA_PLATFORM=offscreen klayout -b -rd gds=$CELL.gds \
     -rd lyp=$PDK_ROOT/sky130A/libs.tech/klayout/tech/sky130A.lyp \
     -rd out=../docs/${CELL}_layout.png -r "$SC/snapshot.py" >/dev/null 2>&1 || true
fi

echo "### 3. LVS (layout netlist vs schematic netlist)"
$M "$SC/extract_lvs.tcl" >/dev/null 2>&1
$NETGEN -batch lvs "${CELL}_lvs.spice $CELL" "../schematic/$CELL.spice $CELL" \
        $PDK_ROOT/sky130A/libs.tech/netgen/sky130A_setup.tcl lvs_report.txt >/dev/null 2>&1 || true
grep -E "^(Circuits match|Netlists match|Netlists do not match|Final result)" lvs_report.txt | tail -2

echo "### 4. PEX (parasitic extraction)"
$M "$SC/extract_pex.tcl" >/dev/null 2>&1
grep -cE "^C" ${CELL}_pex.spice | xargs echo "parasitic capacitors:"

echo "### 5. Pre- vs post-layout simulation"
[ -f ../sim/run_sim.sh ] && bash ../sim/run_sim.sh || echo "(no sim/run_sim.sh for this block yet)"
