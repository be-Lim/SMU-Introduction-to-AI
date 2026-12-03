# 인공지능개론 | Introduction to Artificial Intelligence

상명대학교 **2026학년도 2학기 인공지능개론**의 강의 핵심과 실습을 정리한 저장소입니다. 붓꽃 분류부터 연비 예측, 앙상블, 차원축소, 퍼셉트론과 역전파까지 주차별로 이론과 실습을 연결합니다.

## 1. 교과목 정보

| 항목 | 내용 |
| --- | --- |
| 학교 | 상명대학교 |
| 교과목 | 인공지능개론 (HAIE0015) |
| 수강 학기 | 2026학년도 2학기 |
| 학점 및 수업 구성 | 3학점 · 이론 1시간 / 실습 2시간 |
| 실습 도구 | MATLAB, Python, Excel, 웹 브라우저 |
| 권장 선수과목 | 선형대수학, 확률 및 통계 |
| 주교재 | 단단한 머신러닝 · 조우쯔화 저, 김태헌 역, Jpub |

## 2. 학습 목표

- 분류·회귀·군집이 다루는 문제와 출력의 차이를 설명합니다.
- 입력 특징과 클래스 분포를 시각화하고, 학습·검증·평가 데이터의 역할을 구분합니다.
- 알고리즘을 직접 구현한 뒤 내장 함수나 손계산으로 결과를 비교합니다.

## 3. 주차별 강의와 실습

| 주차 | 주제 | 실습에서 확인할 내용 | 실습 파일 |
| --- | --- | --- | --- |
| 02 | [개요와 MATLAB 기초](00-MATLAB/README.md) | 행렬 곱으로 키·몸무게 예측식 계산 | [파일 목록](00-MATLAB/README.md#1-실습-내용) |
| 03 | [Iris 데이터와 kNN](01-kNN/README.md) | 거리·다수결, 직접 구현, 분류 영역 | [파일 목록](01-kNN/README.md#1-실습-내용) |
| 04 | [군집](02-Clustering/README.md) | 덴드로그램, k-means 중심 갱신, 군집 번호 비교 | [파일 목록](02-Clustering/README.md#1-실습-내용) |
| 05 | [나이브 베이즈](03-NaiveBayes/README.md) | 사전확률과 정규밀도를 이용한 붓꽃 분류 | [파일 목록](03-NaiveBayes/README.md#1-실습-내용) |
| 06 | [결정트리](04-DecisionTree/README.md) | 지니 불순도, 분할 후보, 가지치기 | [파일 목록](04-DecisionTree/README.md#1-실습-내용) |
| 08 | [분류 성능평가](05-Evaluation/README.md) | 혼동행렬과 정확도·민감도·특이도·정밀도 | [파일 목록](05-Evaluation/README.md#1-실습-내용) |
| 09 | [상관·회귀분석](06-Regression/README.md) | Auto MPG 상관분석, 최소제곱법, 단계적 선택법 | [파일 목록](06-Regression/README.md#1-실습-내용) |
| 10 | [랜덤 포레스트와 AdaBoost](07-Ensemble/README.md) | 단일 트리와 랜덤 포레스트 비교, 부스팅의 가중치 조정 | [파일 목록](07-Ensemble/README.md#1-실습-내용) |
| 11 | [공분산과 PCA](08-PCA/README.md) | 공분산 행렬 계산, 원래 특징과 주성분 비교 | [파일 목록](08-PCA/README.md#1-실습-내용) |
| 12 | [퍼셉트론과 로지스틱 회귀](09-Perceptron/README.md) | 붓꽃 50개 분류, 결정 경계, AND 문제 | [파일 목록](09-Perceptron/README.md#1-실습-내용) |
| 14 | [연쇄법칙·역전파와 경사하강법](10-Backpropagation/README.md) | 순전파·역전파, 학습률에 따른 수렴과 발산, 다중 선형회귀 계산 | [파일 목록](10-Backpropagation/README.md#1-실습-내용) |

주차는 Drive의 폴더와 파일명 기준입니다. 성능평가 자료는 Drive에서 8주차이고 PDF 표지에는 7주차로 적혀 있습니다. 역전파 Part 2 자료는 파일명에 14주차, PDF 표지에 13주차로 적혀 있습니다. 폴더 이름 앞의 `00`~`10`은 실습 순번입니다. `00-MATLAB`에서 기초를 다루고 `01-kNN`부터 본 실습이 이어집니다.

## 4. 실행 환경 및 방법

| 환경 | 실행할 실습 |
| --- | --- |
| MATLAB + Statistics and Machine Learning Toolbox | 주제별 폴더의 MATLAB 스크립트를 열어 실행합니다. |
| Python 3 | 성능평가, 퍼셉트론, 연쇄법칙 실습. 별도 패키지 없이 실행합니다. |
| Python 3 + NumPy | 공분산 계산과 NumPy 검산. |
| Excel | 워크북의 예측식, 오차, 가중치 갱신을 확인합니다. |
| 웹 브라우저 | HTML을 내려받아 결정 경계와 학습률 시각화를 실행합니다. |

저장소 루트에서 다음 명령으로 Python 실습을 실행합니다.

```bash
python "05-Evaluation/202210796_임동현.py"
python 08-PCA/covariance.py
python 09-Perceptron/iris_perceptron.py
python 10-Backpropagation/chain_rule.py
python 10-Backpropagation/chain_rule_2.py
```

## 5. 자료 찾는 법

주제별 폴더의 `README.md`는 `01-kNN`의 순서에 맞춰 실습 내용, 데이터, 핵심 원리, 실습 설정 비교, 실행 및 결과 확인, 학습 포인트를 담고 있습니다. 코드·데이터·워크북·HTML·제출본은 주제별 README의 실습 내용에서 열 수 있습니다. 실습 코드와 Drive 원본의 내용이 다른 경우에는 `drive-original/`에 원본을 담았습니다. 강의 PDF는 Drive의 `상명대학교 → 인공지능개론 → 강의자료`에서 볼 수 있습니다.
