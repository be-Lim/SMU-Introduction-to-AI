clear; close all; clc;
% Training Set (AND Problem)
x = [0 0 ; 0 1 ; 1 0 ; 1 1];
x = x';
y = [0.0000 0.0000 0.0000 1.0000];

idx0 = find(y == 0);
idx1 = find(y == 1);

figure;
plot(x(1, idx0), x(2, idx0), 'ro', 'LineWidth', 2); hold on;
plot(x(1, idx1), x(2, idx1), 'bx', 'LineWidth', 2); hold on;xlim([-1 2]); ylim([-1 2]); grid on;
%%
b = 0;
w = ones(2,1); 

xin = -2:0.1:2;
yout = -w(1)/w(2)*xin-b/w(2);

plot(xin, yout); hold on; 
xlim([-1 2]); ylim([-1 2]); grid on;
%%
epoch = 30000; % 학습 횟수
alpha = 0.1; % 학습률 (learning rate)

MSE = zeros(epoch, 1);

% close all;
% figure;
% plot(x(1, idx0), x(2, idx0), 'ro', 'LineWidth', 2); hold on;
% plot(x(1, idx1), x(2, idx1), 'bx', 'LineWidth', 2); hold on;
% xlim([-1 2]); ylim([-1 2]); grid on;
% h = plot(NaN, NaN);
% Training
for i=1:epoch
    % i
    Err = [];
    Yest = [];
    u_w = zeros(size(w));
    u_b = zeros(size(b));
    for kk=1:1:length(x)
        lr = (w')*x(:,kk)+b; % regression part
        Yest(kk) =  1 ./ (1 + exp(-lr)); % logistic part
        Err(kk) =  Yest(kk) - y(kk); % w'x+b - y
        u_w = u_w + ( Yest(kk)*(1-Yest(kk)) * Err(kk) )*x(:,kk);
        u_b = u_b + ( Yest(kk)*(1-Yest(kk)) * Err(kk) );
    end

    u_w = u_w./length(x);
    u_b = u_b./length(x); 

    w = w - alpha*u_w;
    b = b - alpha*u_b;

    %Nean Square Error
    MSE(i,1) = mean(Err.^2);

    fprintf('Reference  ');
    fprintf(' %.4f', y);
    fprintf('\n');
    fprintf('Estimated  ');
    fprintf(' %.4f', Yest);
    fprintf('\n');
    fprintf('Epochs   ');
    fprintf('   %d', i);
    fprintf('\n');
    fprintf('\n');
    % pause(0.005);

    % xin = -2:0.1:2;
    % yout = -w(1)/w(2)*xin-b/w(2);
    % set(h, 'XData', xin, 'YData', yout);
    % drawnow;
    % pause(0.005);
end
%%
%mean square error
figure;
plot(MSE);
MSE(5000)
%%
idx0 = find(y==0);
idx1 = find(y==1);

figure;
plot(x(1, idx0), x(2, idx0), 'ro', 'LineWidth', 2); hold on;
plot(x(1, idx1), x(2, idx1), 'bx', 'LineWidth', 2); hold on;
xlim([-1 2]); ylim([-1 2]); grid on;

xin = -2:0.1:2;
yout = -w(1)/w(2)*xin-b/w(2);


plot(xin, yout); hold on; 
