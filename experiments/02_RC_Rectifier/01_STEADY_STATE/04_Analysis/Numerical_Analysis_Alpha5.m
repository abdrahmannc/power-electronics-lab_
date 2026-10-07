% =========================================================
% ALPHA5 NUMERICAL ANALYSIS
% Starting from beta4 simulation condition
% =========================================================

clear;
clc;
close all;

% Parameters
Vm  = 21.21;          % Peak source voltage [V]
f   = 50;             % Frequency [Hz]
omg = 2*pi*f;         % Angular frequency [rad/s]

Vd  = 0.7;            % Diode forward drop [V]

R   = 100;             % Load resistance [Ohm]
C   = 2e-3;            % Capacitance [F]

RC = R*C;

% =========================================================
% BETA4 SIMULATION INITIAL CONDITION
% =========================================================

tbeta4_simu = 65.17e-3;       % [s]

% From LTspice
vc_beta4_simu = 20.5024431689; % [V]

fprintf('\n');
fprintf('=============================================\n');
fprintf('       BETA4 / ALPHA5 NUMERICAL ANALYSIS\n');
fprintf('=============================================\n');

fprintf('\nBeta4 simulation condition:\n');

fprintf('t_beta4      = %.9f ms\n', ...
    tbeta4_simu*1000);

fprintf('beta4        = %.9f deg\n', ...
    rad2deg(omg*tbeta4_simu));

fprintf('Vc(beta4)    = %.12f V\n', ...
    vc_beta4_simu);

fprintf('RC           = %.6f s\n', RC);


% =========================================================
% OFF REGION
%
% Capacitor discharge after beta4
%
% Vc(t) = Vc(beta4)*exp(-(t-beta4)/RC)
% =========================================================

Vc_off = @(t) ...
    vc_beta4_simu .* ...
    exp(-(t-tbeta4_simu)/RC);


% =========================================================
% SOURCE
% =========================================================

Vs = @(t) Vm*sin(omg*t);


% =========================================================
% ALPHA5 CONDITION
%
% Diode turns ON when:
%
%       Vs(t) - Vd = Vc(t)
%
% Therefore:
%
% F(t) = Vs(t) - Vd - Vc(t)
% =========================================================

F_alpha5 = @(t) ...
    Vm*sin(omg*t) ...
    - Vd ...
    - Vc_off(t);


% =========================================================
% SEARCH FOR FIRST CROSSING AFTER BETA4
% =========================================================

t_start = tbeta4_simu;

% Search one half-cycle forward
t_end = tbeta4_simu + 20e-3;

N = 10000;

t_scan = linspace(t_start,t_end,N);

F_scan = F_alpha5(t_scan);


% =========================================================
% FIND SIGN CHANGES
% =========================================================

idx = find( ...
    F_scan(1:end-1).*F_scan(2:end) <= 0 );


if isempty(idx)

    error('No alpha5 crossing found in the selected interval.');

end


% =========================================================
% FIRST PHYSICAL CROSSING
% =========================================================

i = idx(1);

t_left  = t_scan(i);
t_right = t_scan(i+1);


fprintf('\nAlpha5 bracket:\n');

fprintf('t_left  = %.12f ms\n', ...
    t_left*1000);

fprintf('t_right = %.12f ms\n', ...
    t_right*1000);


% =========================================================
% NUMERICAL ROOT
% =========================================================

talpha5_num = fzero( ...
    F_alpha5, ...
    [t_left t_right] );


% =========================================================
% ALPHA5 ANGLE
% =========================================================

alpha5_rad = omg*talpha5_num;

alpha5_deg = rad2deg(alpha5_rad);


% =========================================================
% VOLTAGES AT ALPHA5
% =========================================================

vc_alpha5_num = Vc_off(talpha5_num);

vs_alpha5 = Vs(talpha5_num);

check_alpha5 = vs_alpha5 - Vd;


% =========================================================
% RESULTS
% =========================================================

fprintf('\n');
fprintf('----------- ALPHA5 NUMERICAL -----------\n');

fprintf('t_alpha5      = %.12f ms\n', ...
    talpha5_num*1000);

fprintf('alpha5        = %.12f deg\n', ...
    alpha5_deg);

fprintf('alpha5        = %.12f rad\n', ...
    alpha5_rad);

fprintf('Vc(alpha5)    = %.12f V\n', ...
    vc_alpha5_num);

fprintf('Vs(alpha5)    = %.12f V\n', ...
    vs_alpha5);

fprintf('Vs(alpha5)-Vd = %.12f V\n', ...
    check_alpha5);


% =========================================================
% CHECK
% =========================================================

fprintf('\n');
fprintf('Check alpha5 condition:\n');

fprintf('Vs - Vd      = %.12f V\n', ...
    check_alpha5);

fprintf('Vc(alpha5)   = %.12f V\n', ...
    vc_alpha5_num);

fprintf('F(alpha5)    = %.3e V\n', ...
    F_alpha5(talpha5_num));


% =========================================================
% DISTANCE FROM BETA4 TO ALPHA5
% =========================================================

fprintf('\n');
fprintf('---------------------------------------------\n');

fprintf('Distance from beta4 to alpha5:\n');

fprintf('Delta t     = %.12f ms\n', ...
    (talpha5_num-tbeta4_simu)*1000);

fprintf('Delta theta = %.12f deg\n', ...
    rad2deg(omg*(talpha5_num-tbeta4_simu)));

fprintf('---------------------------------------------\n');


% =========================================================
% PLOT
% =========================================================

t_plot = linspace( ...
    tbeta4_simu, ...
    talpha5_num + 2e-3, ...
    2000);

Vc_plot = Vc_off(t_plot);

Vs_plot = Vs(t_plot);

figure;

plot(t_plot*1000, ...
    Vs_plot, ...
    'b', ...
    'LineWidth',2);

hold on;

plot(t_plot*1000, ...
    Vs_plot-Vd, ...
    '--', ...
    'Color',[0 0.5 0], ...
    'LineWidth',2);

plot(t_plot*1000, ...
    Vc_plot, ...
    'r', ...
    'LineWidth',2.5);

plot(talpha5_num*1000, ...
    vc_alpha5_num, ...
    'ko', ...
    'MarkerFaceColor','k', ...
    'MarkerSize',7);

grid on;
grid minor;

xlabel('Time [ms]');
ylabel('Voltage [V]');

title('Numerical Determination of \alpha_5');

legend( ...
    'V_s(t)', ...
    'V_s(t)-V_D', ...
    'V_C(t) after \beta_4', ...
    '\alpha_5', ...
    'Location','best');

set(gca,'FontSize',12);