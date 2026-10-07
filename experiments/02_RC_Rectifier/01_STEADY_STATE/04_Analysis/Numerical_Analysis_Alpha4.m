clear;
clc;

% Parameters
Vm  = 21.21;
f   = 50;
omg = 2*pi*f;

Vd  = 0.7;
R   = 100;
C   = 2e-3;

RC = R*C;

% Beta2 simulation initial condition
tbeta2_simu = 25.19e-3;
vc_beta2_simu = 20.4953096747;

fprintf('\n');
fprintf('=============================================\n');
fprintf('       BETA2 / ALPHA3 NUMERICAL ANALYSIS\n');
fprintf('=============================================\n');

fprintf('\nBeta2 simulation condition:\n');
fprintf('t_beta2      = %.9f ms\n', tbeta2_simu*1000);
fprintf('beta2        = %.9f deg\n', rad2deg(omg*tbeta2_simu));
fprintf('Vc(beta2)    = %.9f V\n', vc_beta2_simu);
fprintf('RC           = %.6f s\n', RC);

% Capacitor discharge after beta2
Vc_off = @(t) ...
    vc_beta2_simu .* exp(-(t-tbeta2_simu)/RC);

% Source voltage
Vs = @(t) Vm*sin(omg*t);

% Alpha3 condition
F_alpha3 = @(t) ...
    Vm*sin(omg*t) - Vd - Vc_off(t);

% Search for first crossing after beta2
t_start = tbeta2_simu;
t_end   = tbeta2_simu + 20e-3;

N = 10000;

t_scan = linspace(t_start,t_end,N);
F_scan = F_alpha3(t_scan);

idx = find(F_scan(1:end-1).*F_scan(2:end) <= 0);

if isempty(idx)
    error('No alpha3 crossing found.');
end

% First physical crossing
i = idx(1);

t_left  = t_scan(i);
t_right = t_scan(i+1);

fprintf('\nAlpha3 bracket:\n');
fprintf('t_left      = %.9f ms\n', t_left*1000);
fprintf('t_right     = %.9f ms\n', t_right*1000);

% Numerical solution
talpha3_num = fzero(F_alpha3,[t_left t_right]);

% Alpha3 angle
alpha3_rad = omg*talpha3_num;
alpha3_deg = rad2deg(alpha3_rad);

% Voltages at alpha3
vc_alpha3_num = Vc_off(talpha3_num);
vs_alpha3 = Vs(talpha3_num);
check_alpha3 = vs_alpha3 - Vd;

fprintf('\n');
fprintf('----------- ALPHA3 NUMERICAL -----------\n');

fprintf('t_alpha3      = %.9f ms\n', ...
    talpha3_num*1000);

fprintf('alpha3        = %.9f deg\n', ...
    alpha3_deg);

fprintf('alpha3        = %.9f rad\n', ...
    alpha3_rad);

fprintf('Vc(alpha3)    = %.9f V\n', ...
    vc_alpha3_num);

fprintf('Vs(alpha3)    = %.9f V\n', ...
    vs_alpha3);

fprintf('Vs(alpha3)-Vd = %.9f V\n', ...
    check_alpha3);

fprintf('\nCheck alpha3 condition:\n');

fprintf('Vs - Vd      = %.12f V\n', ...
    check_alpha3);

fprintf('Vc(alpha3)   = %.12f V\n', ...
    vc_alpha3_num);

fprintf('F(alpha3)    = %.3e V\n', ...
    F_alpha3(talpha3_num));

fprintf('\n');
fprintf('---------------------------------------------\n');

fprintf('Distance from beta2 to alpha3:\n');

fprintf('Delta t      = %.9f ms\n', ...
    (talpha3_num-tbeta2_simu)*1000);

fprintf('Delta theta  = %.9f deg\n', ...
    rad2deg(omg*(talpha3_num-tbeta2_simu)));

fprintf('---------------------------------------------\n');

% Plot
t_plot = linspace(tbeta2_simu,talpha3_num+2e-3,2000);

Vs_plot = Vs(t_plot);
Vs_d_plot = Vs_plot - Vd;
Vc_plot = Vc_off(t_plot);

figure;

plot(t_plot*1000,Vs_plot, ...
    'b','LineWidth',2);

hold on;

plot(t_plot*1000,Vs_d_plot, ...
    '--','Color',[0 0.5 0], ...
    'LineWidth',2);

plot(t_plot*1000,Vc_plot, ...
    'r','LineWidth',2.5);

plot(talpha3_num*1000,vc_alpha3_num, ...
    'ko', ...
    'MarkerFaceColor','k', ...
    'MarkerSize',8);

grid on;
grid minor;

xlabel('Time [ms]');
ylabel('Voltage [V]');

title('Numerical Determination of \alpha_3');

legend( ...
    'V_s(t)', ...
    'V_s(t)-V_D', ...
    'V_C(t) after \beta_2', ...
    '\alpha_3', ...
    'Location','best');

xline(tbeta2_simu*1000, ...
    ':k', ...
    '\beta_2');

xline(talpha3_num*1000, ...
    ':m', ...
    '\alpha_3');

set(gca,'FontSize',12);