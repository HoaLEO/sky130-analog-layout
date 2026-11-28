#!/usr/bin/env bash
# Runs the same testbench twice: (1) schematic netlist, (2) post-layout PEX netlist.
set -e
: "${PDK_ROOT:?set PDK_ROOT to the folder that contains sky130A}"
cd "$(dirname "$0")"
run () {  # $1 = DUT netlist, $2 = result prefix
  sed -e "s#PDK_ROOT_PLACEHOLDER#$PDK_ROOT#" -e "s#DUT_PLACEHOLDER#$1#" \
      -e "s#RESULT_PLACEHOLDER#$2#g" tb_inverter.spice > _tb_$2.spice
  ngspice -b _tb_$2.spice > $2.log 2>&1
  cat $2_meas.txt
}
run ../schematic/inverter.spice pre
run ../layout/inverter_pex.spice post
python3 compare.py
