% Cheapest hours for an electrolyzer with a free hydrogen buyer, 2025 day-ahead prices, solved by sorting.
here = fileparts(mfilename('fullpath')); fid = fopen(fullfile(here, '..', 'data', 'smard_2025_hourly.csv')); C = textscan(fid, '%s %f %f %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(fid); p = C{2}; assert(numel(p) == 8760)
k1 = 1000/48.05; k2 = 1000/60.6; full = (k1 + k2)/2; crf = @(r,n) r/(1 - (1 + r)^-n); fixed = 1886e3*(crf(0.07, 25) + 0.04);
c = [p/k1; p/k2]; kg = [ones(size(p))*k1/2; ones(size(p))*k2/2]; [c, o] = sort(c); kg = kg(o); cum = cumsum(kg);
H = (1000:250:8750)'; lcoh = zeros(size(H)); energy = lcoh;
for j = 1:numel(H)
    use = min(max(H(j)*full - (cum - kg), 0), kg); energy(j) = sum(use.*c)/(H(j)*full); lcoh(j) = energy(j) + fixed/(H(j)*full);
end
tab = table(H, energy, lcoh); [~, j] = min(lcoh); disp(tab(j,:)); writetable(tab, fullfile(here, '..', 'results', 'matlab_offtake.csv'));
f = figure('Color', 'w', 'Position', [100 100 760 420]); plot(H, lcoh, H, energy, 'LineWidth', 1.8); grid on; ylim([0 14])
legend('Total cost', 'Electricity only'); xlabel('Equivalent full-load hours per year'); ylabel('EUR/kg H_2'); title('Hydrogen cost on 2025 day-ahead prices (MATLAB)')
exportgraphics(f, fullfile(here, '..', 'figures', 'matlab_offtake.png'), 'Resolution', 160);
