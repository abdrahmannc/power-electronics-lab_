clear;
clc;
close all;

% =========================================================
% Parameters
% =========================================================
Vm  = 21.21;
f   = 50;
omg = 2*pi*f;

Vd  = 0.7;
R   = 100;
C   = 2e-3;

RC = R*C;

% =========================================================
% Beta2 from LTspice
% =========================================================
tbeta2_simu = 25.19e-3;       % [s]
beta2_deg   = rad2deg(omg*tbeta2_simu);

% Measured capacitor voltage at beta2 from LTspice
Vc_beta2 = 20.495309675;      % [V]

fprintf('\n========================================\n');
fprintf('        BETA2 / ALPHA3 ANALYSIS\n');
fprintf('========================================\n');

fprintf('t_beta2       = %.6f ms\n', tbeta2_simu*1000);
fprintf('beta2         = %.6f deg\n', beta2_deg);
fprintf('Vc(beta2)     = %.9f V\n', Vc_beta2);
fprintf('RC            = %.6f s\n', RC);


% =========================================================
% Capacitor voltage during OFF interval
%
% Vc(t) = Vc(beta2)*exp(-(t-tbeta2)/(RC))
% =========================================================
Vc_off = @(t) Vc_beta2 .* ...
    exp(-(t-tbeta2_simu)/RC);


% =========================================================
% Diode turn-on condition
%
% Vm*sin(omega*t) - Vd = Vc(t)
%
% Therefore:
%
% F(t) = Vm*sin(omega*t) - Vd - Vc(t)
%
% alpha3 is the root after beta2
% =========================================================
F = @(t) Vm*sin(omg*t) - Vd - Vc_off(t);


% =========================================================
% Search interval
%
% Start just after beta2.
% One half-cycle later is 10 ms.
% =========================================================
t_start = tbeta2_simu +2e-9;
t_end   = tbeta2_simu + 18.5e-3;


% =========================================================
% Find sign changes automatically
% =========================================================
t_scan = linspace(t_start,t_end,5000);
F_scan = F(t_scan);

idx = find(F_scan(1:end-1).*F_scan(2:end) <= 0,1,'first');

if isempty(idx)
    error('No alpha3 root found in the selected interval.');
end

t_left  = t_scan(idx);
t_right = t_scan(idx+1);


% =========================================================
% Numerical root
% =========================================================
t_alpha3 = fzero(F,[t_left t_right]);


% =========================================================
% Convert alpha3 to angle
% =========================================================
alpha3_rad = omg*t_alpha3;
alpha3_deg = rad2deg(alpha3_rad);


% =========================================================
% Results
% =========================================================
Vc_alpha3 = Vc_off(t_alpha3);

fprintf('\n----------- ALPHA3 NUMERICAL -----------\n');
fprintf('t_alpha3     = %.9f ms\n', t_alpha3*1000);
fprintf('alpha3       = %.9f deg\n', alpha3_deg);
fprintf('Vc(alpha3)   = %.9f V\n', Vc_alpha3);

fprintf('\nCheck diode turn-on condition:\n');
fprintf('Vs(alpha3) - Vd = %.9f V\n', ...
    Vm*sin(omg*t_alpha3)-Vd);

fprintf('Vc(alpha3)     = %.9f V\n', Vc_alpha3);

fprintf('\nF(alpha3)      = %.3e V\n', F(t_alpha3));


% =========================================================
% Plot
% =========================================================
t_plot = linspace(tbeta2_simu,t_end,3000);

Vs_d_plot = Vm*sin(omg*t_plot) - Vd;
Vc_plot   = Vc_off(t_plot);

figure;

plot(t_plot*1000,Vs_d_plot,...
    'b','LineWidth',2);

hold on;

plot(t_plot*1000,Vc_plot,...
    'r','LineWidth',2);

xline(tbeta2_simu*1000,'k--','LineWidth',1.5);
xline(t_alpha3*1000,'m--','LineWidth',1.5);

plot(t_alpha3*1000,Vc_alpha3,...
    'ko','MarkerFaceColor','y','MarkerSize',8);

grid on;
grid minor;

xlabel('Time [ms]');
ylabel('Voltage [V]');

title('\alpha_3: Diode Turn-On Condition');

legend( ...
    'V_s(t)-V_D', ...
    'V_C(t)', ...
    '\beta_2', ...
    '\alpha_3', ...
    'Intersection', ...
    'Location','best');

set(gca,'FontSize',12);
