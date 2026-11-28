# Write GDSII from a Magic cell. env CELL=<name>
set cell $::env(CELL)
load $cell
gds write ${cell}.gds
quit -noprompt
