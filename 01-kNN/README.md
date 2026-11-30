# 01. Iris 데이터와 kNN

**Drive 기준 3주차**

Iris 데이터를 시각화하고, MATLAB 내장 함수와 직접 구현을 통해 kNN 분류 원리를 학습합니다.

[저장소 처음으로](../README.md)

## 1. 실습 내용

| 파일 | 주요 내용 |
| --- | --- |
| [ex1_dataload_visualization.m](ex1_dataload_visualization.m) | 데이터 불러오기, 시각화, 학습·평가 데이터 분리 |
| [ex2_knn_using_matlab.m](ex2_knn_using_matlab.m) | MATLAB 내장 함수로 kNN 분류 |
| [ex3_knn_my_style.m](ex3_knn_my_style.m) | 거리 계산·정렬·다수결로 kNN 직접 구현 |
| [ex4_knn_generalization.m](ex4_knn_generalization.m) | 4개 특징과 3개 클래스로 확장 |
| [ex5_knn_space.m](ex5_knn_space.m) | 격자점 예측을 통한 분류 영역 시각화 |
| [HW3_KNN실습_202210796.txt](HW3_KNN%EC%8B%A4%EC%8A%B5_202210796.txt) | kNN 과제의 GitHub 제출 링크 |

## 2. 데이터

```matlab
load fisheriris;
```

- `meas`: 붓꽃 150개의 특징 행렬 — 꽃받침 길이·너비, 꽃잎 길이·너비
- `species`: 각 샘플의 종 — setosa, versicolor, virginica
- 각 종은 50개 샘플로 구성됩니다.

## 3. kNN 핵심 원리

1. 평가 샘플과 학습 샘플 사이의 유클리드 거리를 계산합니다.
2. 가까운 순서대로 k개의 이웃을 선택합니다.
3. 이웃의 라벨을 다수결하여 클래스를 예측합니다.

```matlab
% 거리 계산
u_dis(i,1) = sqrt(sum((Training_data(i,:) - tmp_data).^2));

% 가까운 이웃 선택
[s_v, s_i] = sort(u_dis, 'ascend');
k_idx = s_i(1:k);

% 다수결
k_group = Training_label(k_idx,1);
final_group(id,1) = mode(k_group);
```

## 4. 실습 설정 비교

| 실습 | 특징 수 | 클래스 수 | 학습 / 평가 | k |
| --- | --- | --- | --- | --- |
| ex2 | 4 | 2 | 60 / 40 | 3 |
| ex3 | 2 | 2 | 60 / 40 | 3 |
| ex4 | 4 | 3 | 90 / 60 | 5 |
| ex5 | 2 | 3 | 90 / 격자점 | 50 |

- ex2는 versicolor·virginica를 `2·3`, ex3는 `1·2`로 표시합니다.
- ex3와 ex4는 직접 구현한 결과를 같은 설정의 내장 함수 결과와 비교합니다.
- ex5의 두 번째 Figure는 전체 격자점, 세 번째 Figure는 예측한 분류 영역입니다.

## 5. 실행 및 결과 확인

MATLAB에서 원하는 `.m` 파일을 열어 실행합니다. 각 파일은 독립적으로 실행할 수 있습니다.

`fitcknn` 사용에는 Statistics and Machine Learning Toolbox가 필요합니다.

실행 직후 명령창에서 결과를 확인합니다.

| ex1 | ex2 | ex3 | ex4 | ex5 |
| --- | --- | --- | --- | --- |
|<img width="1363" height="885" alt="image" src="https://github.com/user-attachments/assets/dc2b8e5e-997a-4f67-b555-ee3da4660f1a" />|<img width="1328" height="852" alt="image" src="https://github.com/user-attachments/assets/e566850e-8ce8-45ba-a9ac-f10d2c1d5428" />|<img width="1329" height="848" alt="image" src="https://github.com/user-attachments/assets/784a9ab6-e50f-4388-9618-59a8fe9ce047" />|<img width="1323" height="848" alt="image" src="https://github.com/user-attachments/assets/4a9da1db-a9ce-48c8-82b0-bf75dd8a3b7d" />|<img width="1363" height="885" alt="image" src="https://github.com/user-attachments/assets/18540154-4806-40f8-9947-750086e4bd32" />|
|<img width="1363" height="885" alt="image" src="https://github.com/user-attachments/assets/134465ee-7139-463f-8c99-7d5883fd68ab" />|<img width="1323" height="848" alt="image" src="https://github.com/user-attachments/assets/9b7146fa-30cd-4be4-9c02-b7237f2f0457" />|<img width="1323" height="848" alt="image" src="https://github.com/user-attachments/assets/e331822b-c7f8-40d8-be9f-ed505e9527d4" />|<img width="1308" height="848" alt="image" src="https://github.com/user-attachments/assets/b27872e4-9451-4dc5-aad5-8408bd597ffc" />|<img width="1333" height="852" alt="image" src="https://github.com/user-attachments/assets/3e69acb2-f89b-4a6d-9f30-5be3c3095633" />|
|<img width="1363" height="885" alt="image" src="https://github.com/user-attachments/assets/122f760a-8df3-46f1-8a4f-60b12bc1154f" />| | | |<img width="1333" height="852" alt="image" src="https://github.com/user-attachments/assets/077bc712-d152-432c-92ea-6052694b0e76" />|



## 6. 학습 포인트

- 특징 조합에 따른 클래스 분포 차이
- k값에 따른 예측과 분류 영역의 변화
- 직접 구현과 내장 함수의 결과 비교
- 학습 데이터와 평가 데이터 분리의 중요성

자료 · `3주차_유사성기반인공지능KNN.pdf` 18~23쪽(학습·검증·평가), 25~27쪽(거리와 k), 28~47쪽(Iris 실습·과제).
