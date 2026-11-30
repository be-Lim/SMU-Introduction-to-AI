# 09. 퍼셉트론과 로지스틱 회귀

**Drive 기준 12주차**

가중합과 활성화 함수가 분류 결과를 어떻게 정하는지 붓꽃 50개와 AND 문제로 확인합니다.

[저장소 처음으로](../README.md)

## 1. 실습 내용

| 파일 | 주요 내용 |
| --- | --- |
| [iris_perceptron.py](iris_perceptron.py) | 붓꽃 50개로 학습하고 에폭별 오분류와 예측 출력 |
| [iris_perceptron.py (Drive 원본)](drive-original/iris_perceptron.py) | Drive의 퍼셉트론 참고 코드 |
| [logistic_and_ex_1.m](logistic_and_ex_1.m) | 시그모이드를 적용한 AND 문제 첫 번째 예제 |
| [logistic_and_ex_2.m](logistic_and_ex_2.m) | 시그모이드를 적용한 AND 문제 두 번째 예제 |
| [퍼셉트론 핵심 정리와 계산 실습.xlsx](%ED%8D%BC%EC%85%89%ED%8A%B8%EB%A1%A0%20%ED%95%B5%EC%8B%AC%20%EC%A0%95%EB%A6%AC%EC%99%80%20%EA%B3%84%EC%82%B0%20%EC%8B%A4%EC%8A%B5.xlsx) | 퍼셉트론 핵심 개념과 계산 연습 |
| [202210796_퍼셉트론과제.xlsx](202210796_%ED%8D%BC%EC%85%89%ED%8A%B8%EB%A1%A0%EA%B3%BC%EC%A0%9C.xlsx) | Iris 50개 과제의 계산과 분류 결과 |
| [iris_linear_decision_boundary.html](iris_linear_decision_boundary.html) | Iris의 선형 결정 경계 시각화 |
| [linear_classifier_f_of_x_explorer.html](linear_classifier_f_of_x_explorer.html) | 가중치·편향에 따른 가중합 탐색 |
| [퍼셉트론_파이썬구현_202210796.txt](%ED%8D%BC%EC%85%89%ED%8A%B8%EB%A1%A0_%ED%8C%8C%EC%9D%B4%EC%8D%AC%EA%B5%AC%ED%98%84_202210796.txt) | 퍼셉트론 과제의 GitHub 제출 링크 |

## 2. 데이터

Python은 실습 예제의 첫 10개에 Fisher Iris 표본 40개를 더해 Setosa와 Versicolor를 25개씩 사용합니다. 특징은 꽃받침·꽃잎의 길이와 너비입니다.

## 3. 핵심 원리

`s = wᵀx + b`가 0이면 결정 경계 위입니다. 퍼셉트론은 `s ≥ 0`일 때 Versicolor(+1), 그보다 작으면 Setosa(−1)로 분류합니다. 정답과 예측이 다르면 `δ = η(t − ŷ)`를 계산해 `w ← w + δx`, `b ← b + δ`로 갱신합니다. 로지스틱 회귀는 가중합에 시그모이드를 적용합니다.

## 4. 실습 설정 비교

Python의 초기 가중치와 편향은 0이고, 학습률은 0.01입니다. 아래 정답 수는 학습한 표본을 다시 예측한 결과입니다.

| 사용한 특징 | 수렴 에폭 | 학습 데이터 정답 수 |
| --- | ---: | ---: |
| 꽃받침·꽃잎 길이와 너비 | 5 | 50/50 |
| 꽃잎 길이·너비 | 2 | 50/50 |
| 꽃받침 길이·너비 | 10 | 50/50 |

## 5. 실행 및 결과 확인

저장소 루트에서 실행합니다.

```bash
python 09-Perceptron/iris_perceptron.py
```

Excel의 기본식 `PL + PW − 4`는 50개를 모두 맞혔고, 편향을 −5로 바꾸면 47개를 맞혔습니다.

## 6. 학습 포인트

- 편향을 바꾸면 가중합 전체가 같은 값만큼 변하고 결정 경계가 이동합니다.
- AND 예제에서는 시그모이드 미분 인자를 곱하는 갱신식과 잔차만 사용하는 갱신식을 비교합니다.

자료 · `12주차_인공신경망_퍼셉트론_로짓회귀분석.pdf` 3~12쪽(모델·결정 경계), 15~38쪽(퍼셉트론), 39~54쪽(비용 함수·경사하강).
