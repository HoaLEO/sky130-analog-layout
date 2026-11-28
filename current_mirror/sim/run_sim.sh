#!/usr/bin/env bash
# Runs the testbench on the schematic netlist, and on the PEX netlist once it exists.
set -e
: "${PDK_ROOT:?set PDK_ROOT}"
cd "$(dirname "$0")"
run () {
  sed -e "s#PDK_ROOT_PLACEHOLDER#$PDK_ROOT#" -e "s#DUT_PLACEHOLDER#$1#" \
      -e "s#RESULT_PLACEHOLDER#$2#g" tb_cmirror.spice > _tb_$2.spice
  ngspice -b _tb_$2.spice > $2.log 2>&1
  echo "--- $2 ---"; grep -E "^[a-z_0-9]+ *=|^[a-z_]+ = " $2.log || tail -20 $2.log
}
run ../schematic/cmirror.spice pre
[ -f ../layout/cmirror_pex.spice ] && run ../layout/cmirror_pex.spice post || echo "(no PEX netlist yet)"
sed "s#PDK_ROOT_PLACEHOLDER#$PDK_ROOT#" tb_cmirror_mc.spice > _mc.spice && ngspice -b _mc.spice 2>/dev/null | grep "^MC"
python3 compare.py
