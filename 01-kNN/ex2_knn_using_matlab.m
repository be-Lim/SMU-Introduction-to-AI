% clear: 작업공간의 변수를 모두 지워라
% close all: 그림이 떠 있다면 다 지워라
% clc: 명령창에 있는걸 다 지워라
clear; close all; clc;

% 붓꽃 데이터 불러오기
% meas 1열: sepal length
% meas 2열: sepal width
% meas 3열: petal length
% meas 4열: petal width
% species: 꽃 종류
load fisheriris;

%% 각 종을 숫자로 표현 1: setosa, 2: versicolor, 3: virginica
spcs2num = [];
for k=1:1:length(species)
    if strcmp(species(k), 'setosa') == 1
        spcs2num(k,1) = 1;
    elseif strcmp(species(k), 'versicolor') == 1
        spcs2num(k,1) = 2;
    elseif strcmp(species(k), 'virginica') == 1
        spcs2num(k,1) = 3;
    end
end

%% 학습 데이터와 평가 데이터 나누기
% 1~50: setosa, 51~100: versicolor, 101~150: virginica
% 이번은 편의상 versicolor와 verginica로 나눠본다
% 학습 데이터. 71~100: versicolor, 121~150: virginica 총 60개
% 평가 데이터. 51~70: versicolor, 101~120: virginica 총 40개
tr_id = [71:1:100 121:1:150];
Training_data = meas(tr_id,:);
Training_label = spcs2num(tr_id,:);

ts_id = [51:1:70 101:1:120];
Test_data = meas(ts_id,:);
Test_label = spcs2num(ts_id,:);

%% 매트랩 내부 함수를 이용한 KNN 모델 만들기 (학습 시 결정해야 할 것: k, 거리를 어떤 방법을 할지)
k = 3;
mdl = fitcknn(Training_data, Training_label, 'NumNeighbors', k, 'Distance', 'euclidean');

%% 평가 # 1: test의 첫번째 데이터 넣기
result = predict(mdl, Test_data(1,:));

%% 평가 # 2: test의 모든 데이터 넣기
result = predict(mdl, Test_data);

%% 그려보기
figure;
subplot(211); bar(Test_label); axis tight;
subplot(212); bar(result); axis tight;

figure;
subplot(311); bar(Test_label); axis tight;
subplot(312); bar(result); axis tight;
subplot(313); bar(Test_label-result); axis tight;