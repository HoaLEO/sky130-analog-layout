drc off
load ota5t -silent
snap internal
select top cell
erase *
# row of 6 gates: W=5.0 L=1.0 ndiff
box 0.000um 8.600um 9.360um 13.600um; paint ndiff
box 0.155um 8.660um 0.325um 13.540um; paint ndc
box 1.635um 8.660um 1.805um 13.540um; paint ndc
box 3.115um 8.660um 3.285um 13.540um; paint ndc
box 4.595um 8.660um 4.765um 13.540um; paint ndc
box 6.075um 8.660um 6.245um 13.540um; paint ndc
box 7.555um 8.660um 7.725um 13.540um; paint ndc
box 9.035um 8.660um 9.205um 13.540um; paint ndc
# row of 4 gates: W=6.0 L=1.0 ndiff
box 1.480um 0.000um 7.880um 6.000um; paint ndiff
box 1.635um 0.060um 1.805um 5.940um; paint ndc
box 3.115um 0.060um 3.285um 5.940um; paint ndc
box 4.595um 0.060um 4.765um 5.940um; paint ndc
box 6.075um 0.060um 6.245um 5.940um; paint ndc
box 7.555um 0.060um 7.725um 5.940um; paint ndc
# row of 6 gates: W=2.0 L=1.0 pdiff
box 0.000um 16.600um 9.360um 18.600um; paint pdiff
box 0.155um 16.660um 0.325um 18.540um; paint pdc
box 1.635um 16.660um 1.805um 18.540um; paint pdc
box 3.115um 16.660um 3.285um 18.540um; paint pdc
box 4.595um 16.660um 4.765um 18.540um; paint pdc
box 6.075um 16.660um 6.245um 18.540um; paint pdc
box 7.555um 16.660um 7.725um 18.540um; paint pdc
box 9.035um 16.660um 9.205um 18.540um; paint pdc
# VGND rail
box -1.700um -2.200um 11.060um -0.800um; paint li
box -1.700um -2.200um 11.060um -0.800um; paint metal1
box -0.400um -1.545um 9.760um -1.375um; paint mcon
box 0.000um -2.100um 9.360um -1.700um; paint psubdiff
box 0.200um -1.985um 9.160um -1.815um; paint psc
box -1.450um -2.100um -0.950um 13.600um; paint psubdiff
box -1.285um -1.900um -1.115um 13.400um; paint psc
box -1.285um -2.200um -1.115um 13.480um; paint li
box 10.310um -2.100um 10.810um 13.600um; paint psubdiff
box 10.475um -1.900um 10.645um 13.400um; paint psc
box 10.475um -2.200um 10.645um 13.480um; paint li
# M5 tail current source
box 1.635um -1.000um 1.805um 6.020um; paint li
box 3.115um -1.000um 3.285um 6.020um; paint li
box 6.075um -1.000um 6.245um 6.020um; paint li
box 7.555um -1.000um 7.725um 6.020um; paint li
box 1.960um -1.250um 2.960um 6.130um; paint poly
box 2.375um -1.135um 2.545um -0.965um; paint pcontact
box 2.375um -1.215um 2.545um -0.885um; paint li
box 6.400um -1.250um 7.400um 6.130um; paint poly
box 6.815um -1.135um 6.985um -0.965um; paint pcontact
box 6.815um -1.215um 6.985um -0.885um; paint li
box 3.440um -0.130um 4.440um 6.700um; paint poly
box 4.920um -0.130um 5.920um 6.700um; paint poly
box 3.035um 6.350um 5.920um 6.700um; paint poly
box 3.115um 6.440um 3.285um 6.610um; paint pcontact
box 3.115um 6.360um 3.285um 6.690um; paint li
box 3.115um 6.440um 3.285um 6.610um; paint mcon
box -0.600um 6.375um 3.345um 6.675um; paint metal1
box 0.095um 7.200um 9.265um 7.600um; paint metal1
box 4.595um -0.020um 4.765um 7.500um; paint li
box 4.595um 7.315um 4.765um 7.485um; paint mcon
box 0.155um 7.200um 0.325um 13.620um; paint li
box 0.155um 7.315um 0.325um 7.485um; paint mcon
box 3.115um 7.200um 3.285um 13.620um; paint li
box 3.115um 7.315um 3.285um 7.485um; paint mcon
box 6.075um 7.200um 6.245um 13.620um; paint li
box 6.075um 7.315um 6.245um 7.485um; paint mcon
box 9.035um 7.200um 9.205um 13.620um; paint li
box 9.035um 7.315um 9.205um 7.485um; paint mcon
# input pair M1/M2 (ABBA) + dummies
box 1.960um 7.910um 2.960um 13.730um; paint poly
box 6.400um 7.910um 7.400um 13.730um; paint poly
box 3.440um 8.470um 4.440um 14.300um; paint poly
box 4.920um 8.470um 5.920um 14.300um; paint poly
box 1.960um 7.910um 7.400um 8.260um; paint poly
box 4.595um 8.000um 4.765um 8.170um; paint pcontact
box 4.595um 7.920um 4.765um 8.250um; paint li
box 4.595um 8.000um 4.765um 8.170um; paint mcon
box -0.600um 7.935um 4.825um 8.235um; paint metal1
box 3.035um 13.950um 5.920um 14.300um; paint poly
box 3.115um 14.040um 3.285um 14.210um; paint pcontact
box 3.115um 13.960um 3.285um 14.290um; paint li
box 3.115um 14.040um 3.285um 14.210um; paint mcon
box -0.600um 13.975um 3.345um 14.275um; paint metal1
box 0.480um 7.150um 1.480um 13.730um; paint poly
box 0.895um 7.315um 1.065um 7.485um; paint pcontact
box 0.895um 7.235um 1.065um 7.565um; paint li
box 0.895um 7.315um 1.065um 7.485um; paint mcon
box 7.880um 7.150um 8.880um 13.730um; paint poly
box 8.295um 7.315um 8.465um 7.485um; paint pcontact
box 8.295um 7.235um 8.465um 7.565um; paint li
box 8.295um 7.315um 8.465um 7.485um; paint mcon
box 1.635um 8.580um 1.805um 18.620um; paint li
box 4.595um 8.580um 4.765um 18.620um; paint li
box 7.555um 8.580um 7.725um 18.620um; paint li
box 1.575um 14.600um 7.785um 15.000um; paint metal1
box 1.635um 14.715um 1.805um 14.885um; paint mcon
box 7.555um 14.715um 7.725um 14.885um; paint mcon
box 4.595um 15.365um 4.765um 15.535um; paint mcon
box 4.535um 15.300um 9.960um 15.600um; paint metal1
# PMOS mirror load M3/M4 + dummies, n-well
box -0.300um 15.850um 9.660um 20.900um; paint nwell
box 1.960um 16.050um 2.960um 18.730um; paint poly
box 3.440um 16.050um 4.440um 18.730um; paint poly
box 4.920um 16.050um 5.920um 18.730um; paint poly
box 6.400um 16.050um 7.400um 18.730um; paint poly
box 1.960um 16.050um 7.400um 16.400um; paint poly
box 3.115um 16.140um 3.285um 16.310um; paint pcontact
box 3.115um 16.060um 3.285um 16.390um; paint li
box 1.635um 16.060um 3.285um 16.390um; paint li
box 0.480um 16.470um 1.480um 19.850um; paint poly
box 0.895um 19.565um 1.065um 19.735um; paint pcontact
box 0.895um 19.485um 1.065um 19.815um; paint li
box 7.880um 16.470um 8.880um 19.850um; paint poly
box 8.295um 19.565um 8.465um 19.735um; paint pcontact
box 8.295um 19.485um 8.465um 19.815um; paint li
box 0.155um 16.580um 0.325um 19.600um; paint li
box 3.115um 16.580um 3.285um 19.600um; paint li
box 6.075um 16.580um 6.245um 19.600um; paint li
box 9.035um 16.580um 9.205um 19.600um; paint li
# VPWR rail
box -0.600um 19.400um 9.960um 20.800um; paint li
box -0.600um 19.400um 9.960um 20.800um; paint metal1
box -0.400um 19.975um 9.760um 20.145um; paint mcon
box 0.000um 20.300um 9.360um 20.700um; paint nsubdiff
box 0.200um 20.415um 9.160um 20.585um; paint nsc
box -0.400um 6.525um -0.400um 6.525um; label VBIAS c metal1
box -0.400um 8.085um -0.400um 8.085um; label VINP c metal1
box -0.400um 14.125um -0.400um 14.125um; label VINN c metal1
box 9.760um 15.450um 9.760um 15.450um; label VOUT c metal1
box -0.400um 20.100um -0.400um 20.100um; label VPWR c metal1
box 0.455um 7.400um 0.455um 7.400um; label tail c metal1
box 2.235um 14.800um 2.235um 14.800um; label n1 c metal1
box -0.400um -1.500um -0.400um -1.500um; label VGND c metal1
select clear; findlabel VINP; port make 1
select clear; findlabel VINN; port make 2
select clear; findlabel VOUT; port make 3
select clear; findlabel VBIAS; port make 4
select clear; findlabel VPWR; port make 5
select clear; findlabel VGND; port make 6
select clear
save ota5t
quit -noprompt

