
% Parameters
Vm = 21.21;
omg = 2*pi*50;
Vd = 0.7;
R=100;
C=2e-3;

% Beta1 times
tbeta1_theory = 5.05e-3;
tbeta1_simu   = 5.2162118e-3;

% VC at Beta1 Theory
vc_beta1_theory = Vm*sin(omg*tbeta1_theory) - Vd;

%20.50186

% VC at Beta1 Simulation time
vc_beta1_simu_time = Vm*sin(omg*tbeta1_simu) - Vd;



% Results
fprintf('\n===== VC AT BETA1 =====\n');

fprintf('t_beta1_theory = %.9f ms\n', tbeta1_theory*1000);
fprintf('VC_theory      = %.6f V\n', vc_beta1_theory);

fprintf('\nt_beta1_simu   = %.9f ms\n', tbeta1_simu*1000);
fprintf('VC_at_simu_time (theory equation) = %.6f V\n', vc_beta1_simu_time);

fprintf('\nDifference = %.6f V\n', ...
    vc_beta1_simu_time - vc_beta1_theory);

f = @(t) Vm*sin(omg*t)  - vc_beta1_simu_time*exp(-(t-tbeta1_simu)/R*C)   - Vd;



bracket2=tbeta1_simu+19.57e-3;


f2=f(bracket2);

root=fzero(f,[tbeta1_simu bracket2])

alpha2_rad=2*pi*50*root;

alpha2_deg=rad2deg(alpha2_rad);

disp("Alpha2 rad "+ root);
disp("Alpha 2 Deg " +alpha2_deg);
r=alpha2_deg-360;
disp("Root "+root);
disp("Alpha2 "+ r); 

vs_alpha1

%% 
% =========================================================
% Original sine vs exponential
% =========================================================
% Parameters
% Parameters
Vm  = 21.21;
omg = 2*pi*50;
Vd  = 0.7;
R   = 100;
C   = 2e-3;

tbeta1_simu = 5.2162118e-3;

% Capacitor voltage at beta1
Vc0 = Vm*sin(omg*tbeta1_simu) - Vd;

% Time vector
% Extend well beyond one OFF interval so the exponential is visible
t = linspace(tbeta1_simu, 0.20, 5000);

% Source
Vs = Vm*sin(omg*t);

% Source minus diode drop
Vs_d = Vs - Vd;

% Capacitor discharge
Vc = Vc0 .* exp(-(t-tbeta1_simu)/(R*C));

% Plot
figure;

plot(t*1000, Vs, ...
    'b', 'LineWidth', 2);

hold on;

plot(t*1000, Vs_d, ...
    '--', 'Color',[0 0.5 0], 'LineWidth', 2);

plot(t*1000, Vc, ...
    'r', 'LineWidth', 3);

grid on;
grid minor;

xlabel('Time [ms]');
ylabel('Voltage [V]');

title(['Intersection: Sinusoid and Capacitor Exponentia' ...
    'l']);

legend( ...
    'V_s(t)', ...
    'V_s(t)-V_D', ...
    'V_C(t)', ...
    'Location','best');

xlim([0 200]);
ylim([-25 25]);

set(gca,'FontSize',12);