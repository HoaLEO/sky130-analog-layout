# Extract a netlist for LVS (devices + connectivity, no parasitics). env CELL=<name>
set cell $::env(CELL)
load $cell
select top cell
extract path ext
extract all
ext2spice lvs
ext2spice -p ext -o ${cell}_lvs.spice
quit -noprompt
