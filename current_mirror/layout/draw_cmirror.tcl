drc off
load cmirror -silent
snap internal
select top cell
erase *
# row of 6 gates: W=2.0 L=1.0 ndiff
box 0.000um 0.000um 9.360um 2.000um; paint ndiff
box 0.155um 0.060um 0.325um 1.940um; paint ndc
box 1.635um 0.060um 1.805um 1.940um; paint ndc
box 3.115um 0.060um 3.285um 1.940um; paint ndc
box 4.595um 0.060um 4.765um 1.940um; paint ndc
box 6.075um 0.060um 6.245um 1.940um; paint ndc
box 7.555um 0.060um 7.725um 1.940um; paint ndc
box 9.035um 0.060um 9.205um 1.940um; paint ndc
# gate poly: A/B gates go up to a common poly bar; dummies go down to VGND
box 1.960um -0.130um 2.960um 2.700um; paint poly
box 3.440um -0.130um 4.440um 2.700um; paint poly
box 4.920um -0.130um 5.920um 2.700um; paint poly
box 6.400um -0.130um 7.400um 2.700um; paint poly
box 1.555um 2.350um 7.400um 2.700um; paint poly
box 1.635um 2.440um 1.805um 2.610um; paint pcontact
box 1.635um 2.360um 1.805um 2.690um; paint li
box 0.480um -1.250um 1.480um 2.130um; paint poly
box 0.895um -1.135um 1.065um -0.965um; paint pcontact
box 0.895um -1.215um 1.065um -0.885um; paint li
box 7.880um -1.250um 8.880um 2.130um; paint poly
box 8.295um -1.135um 8.465um -0.965um; paint pcontact
box 8.295um -1.215um 8.465um -0.885um; paint li
# VGND rail (li + met1) with p-substrate tap underneath
box -0.400um -2.200um 9.760um -0.800um; paint li
box -0.400um -2.200um 9.760um -0.800um; paint metal1
box -0.200um -1.545um 9.560um -1.375um; paint mcon
box 0.000um -2.100um 9.360um -1.700um; paint psubdiff
box 0.200um -1.985um 9.160um -1.815um; paint psc
box 0.155um -1.000um 0.325um 2.020um; paint li
box 3.115um -1.000um 3.285um 2.020um; paint li
box 6.075um -1.000um 6.245um 2.020um; paint li
box 9.035um -1.000um 9.205um 2.020um; paint li
# IREF and IOUT buses (met1)
box -0.400um 3.200um 9.760um 3.600um; paint metal1
box -0.400um 4.000um 9.760um 4.400um; paint metal1
box 1.635um -0.020um 1.805um 3.600um; paint li
box 1.635um 3.315um 1.805um 3.485um; paint mcon
box 7.555um -0.020um 7.725um 3.600um; paint li
box 7.555um 3.315um 7.725um 3.485um; paint mcon
box 4.595um -0.020um 4.765um 4.400um; paint li
box 4.595um 4.115um 4.765um 4.285um; paint mcon
box -0.100um 3.400um -0.100um 3.400um; label IREF c metal1
box -0.100um 4.200um -0.100um 4.200um; label IOUT c metal1
box -0.100um -1.000um -0.100um -1.000um; label VGND c metal1
select clear; findlabel IREF; port make 1
select clear; findlabel IOUT; port make 2
select clear; findlabel VGND; port make 3
select clear
save cmirror
quit -noprompt

