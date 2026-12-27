% Electrolyzer and tank sized in MATLAB with the own LP solver lp_ipm.m: six electrolyzer prices for two weeks, then the full year.
here = fileparts(mfilename('fullpath')); q = readmatrix(fullfile(here, '..', 'gams', 'prices_two_weeks.csv'), 'OutputType', 'double', 'Range', 'B1');
capex = [600; 900; 1200; 1500; 1886; 2300]; [lcoh, cap_MW, tank_kg, iterations] = deal(zeros(6, 1));
for j = 1:6, [lcoh(j), cap_MW(j), tank_kg(j), iterations(j)] = plant(q, capex(j)); end
tab = table(capex, lcoh, cap_MW, tank_kg, iterations); disp(tab); writetable(tab, fullfile(here, '..', 'results', 'matlab_capex.csv'));
fid = fopen(fullfile(here, '..', 'data', 'smard_2025_hourly.csv')); h = strsplit(fgetl(fid), ','); r = textscan(fid, repmat('%s', 1, numel(h)), 'Delimiter', ','); fclose(fid);
year = str2double(r{strcmp(h, 'price_eur_mwh')}); tic; [l, c, s, it] = plant(year, 1886); t = toc;
full = table(l, c, s, it, 'VariableNames', {'lcoh','cap_MW','tank_kg','iterations'}); disp(full); fprintf('full year: %d hours, %.1f s\n', numel(year), t);
writetable(full, fullfile(here, '..', 'results', 'matlab_full_year.csv'));
f = figure('Color', 'w', 'Position', [100 100 760 420]); yyaxis left; plot(capex, cap_MW, 'o-', 'LineWidth', 1.6); ylabel('Best electrolyzer size, MW')
yyaxis right; plot(capex, lcoh, 's-', 'LineWidth', 1.6); ylabel('Hydrogen cost, EUR/kg'); xlabel('Electrolyzer price, EUR/kW'); grid on
title('Cheap electrolyzers become larger (MATLAB, own LP solver)'); exportgraphics(f, fullfile(here, '..', 'figures', 'matlab_capex.png'), 'Resolution', 160);
function [lcoh, cap, tank, it] = plant(price, capex)
n = numel(price); w = 8760/n; I = speye(n); O = sparse(n, n); L = I - I(:, [2:n 1])'; one = ones(n, 1); z = sparse(n, 1); D = 100;
fE = 1000*capex*(0.07/(1 - 1.07^-25) + 0.04); fT = 450*(0.07/(1 - 1.07^-20) + 0.02);
A = [-1000/48.05*I, -1000/60.6*I, L, z, z, sparse(n, 3*n); I O O -0.5*one z I O O; O I O -0.5*one z O I O; O O I z -one O O I];
[x, f, it] = lp_ipm([w*price; w*price; zeros(n, 1); fE; fT; zeros(3*n, 1)], A, [-D*one; zeros(3*n, 1)]);
lcoh = f/(D*8760); cap = x(3*n + 1); tank = x(3*n + 2);
end
