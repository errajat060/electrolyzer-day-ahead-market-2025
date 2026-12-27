$title How the electrolyzer price changes the best plant, two weeks of 2025 (LP)
* Prices: SMARD, Bundesnetzagentur, CC BY 4.0. Costs: PyPSA technology-data, year 2030.
$offdigit
$eolcom #
set t / t1*t336 /;
parameter price(t) /
$ondelim
$include prices_two_weeks.csv
$offdelim
/;
scalars k1, k2, fE EUR per MW and year, fT EUR per kg and year, w weight, dem kg per h / 100 /;
k1 = 1000/48.05; k2 = 1000/60.6; w = 8760/card(t);
fE = 1886000*(0.07/(1 - 1.07**(-25)) + 0.04); fT = 450*(0.07/(1 - 1.07**(-20)) + 0.02);
positive variables p1(t), p2(t), s(t), cap MW, tank kg; variable z EUR per year;
equations bal(t), u1(t), u2(t), us(t), obj;
bal(t).. s(t) =e= s(t--1) + k1*p1(t) + k2*p2(t) - dem;
u1(t)..  p1(t) =l= 0.5*cap;
u2(t)..  p2(t) =l= 0.5*cap;
us(t)..  s(t) =l= tank;
obj..    z =e= w*sum(t, price(t)*(p1(t) + p2(t))) + fE*cap + fT*tank;
model h2 / all /;
set j / 1*6 /; parameter cx(j) EUR per kW / 1 600, 2 900, 3 1200, 4 1500, 5 1886, 6 2300 /;
file out / '../results/gams_capex.csv' /; put out; out.nd = 6; put 'capex,lcoh,cap_MW,tank_kg' /;
loop(j, fE = 1000*cx(j)*(0.07/(1 - 1.07**(-25)) + 0.04); solve h2 using lp minimizing z; abort$(h2.modelstat > 1) 'no optimum found';
  put cx(j):0:0 ',' (z.l/(dem*8760)):0:6 ',' cap.l:0:5 ',' tank.l:0:3 /; );
putclose;
