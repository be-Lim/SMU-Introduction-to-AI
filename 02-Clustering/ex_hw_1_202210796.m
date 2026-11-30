clear all; close all; clc;

load fisheriris.mat;

% sepal length/width, petal length/width 이용
setdata = [];
setdata = meas(:,:);

spcs2num = [];
for k=1:1:length(species)
    if strcmp(species(k), 'setosa') == 1
        spcs2num(k,1) = 3;
    elseif strcmp(species(k), 'versicolor') == 1
        spcs2num(k,1) = 2;
    elseif strcmp(species(k), 'virginica') == 1
        spcs2num(k,1) = 1;
    end
end

% 매트랩 내부함수. 출력: mat_label: 그룹 할당 결과, mat_CP: 각 그룹의 중심 좌표
[mat_label, mat_CP] = kmeans(setdata, 3, 'Start', setdata(1:3,:));

figure;
subplot(211); bar(mat_label); axis tight; title('추정: kmeans');
subplot(212); bar(spcs2num); axis tight; title('정답');

grp = 3;
class = [1 2 3];

[Final_label, my_CP] = my_kmeans_202210796(setdata, grp, class);

figure;
subplot(311); plot(mat_label); axis tight; title('matlab 추정: kmeans');
subplot(312); plot(Final_label); axis tight; title('my 추정: kmeans');
subplot(313); plot(mat_label-Final_label); axis tight; title('차이');