# Extract a netlist WITH parasitic capacitance (and resistance) for post-layout sim. env CELL=<name>
set cell $::env(CELL)
load $cell
select top cell
extract path ext
extract do resistance
extract all
ext2sim labels on
ext2sim -p ext
extresist tolerance 10
extresist all
ext2spice lvs
ext2spice cthresh 0
ext2spice extresist on
ext2spice -p ext -o ${cell}_pex.spice
quit -noprompt
