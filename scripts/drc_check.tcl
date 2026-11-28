# usage: magic -dnull -noconsole -rcfile $PDK_ROOT/sky130A/libs.tech/magic/sky130A.magicrc drc_check.tcl   (env CELL=<name>)
set cell $::env(CELL)
load $cell
select top cell
drc style drc(full)
drc check
drc catchup
set n [drc list count total]
puts "=== DRC ($cell): $n error tile(s) ==="
drc why
quit -noprompt
