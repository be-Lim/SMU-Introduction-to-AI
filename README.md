# 인공지능개론 | Introduction to Artificial Intelligence

상명대학교 **2026학년도 2학기 인공지능개론**의 강의 핵심과 MATLAB·Python 실습을 정리한 저장소입니다. 붓꽃 분류부터 연비 예측, 앙상블, 차원축소, 퍼셉트론까지 주차별로 이론과 실습을 연결합니다.

## 1. 교과목 정보

| 항목 | 내용 |
| --- | --- |
| 학교 | 상명대학교 |
| 교과목 | 인공지능개론 (HAIE0015) |
| 수강 학기 | 2026학년도 2학기 |
| 학점 및 수업 구성 | 3학점 · 이론 1시간 / 실습 2시간 |
| 실습 도구 | MATLAB, Python, Excel |
| 권장 선수과목 | 선형대수학, 확률 및 통계 |
| 주교재 | 단단한 머신러닝 · 조우쯔화 저, 김태헌 역, Jpub |

## 2. 학습 목표

- 분류·회귀·군집이 다루는 문제와 출력의 차이를 설명합니다.
- 입력 특징과 클래스 분포를 시각화하고, 학습·검증·평가 데이터의 역할을 구분합니다.
- 알고리즘을 직접 구현한 뒤 내장 함수나 손계산으로 결과를 비교합니다.

## 3. 주차별 강의와 실습

| 주차 | 주제 | 실습에서 확인할 내용 | 저장소 코드 |
| --- | --- | --- | --- |
| 02 | [개요와 MATLAB 기초](weeks/02-overview.md) | 행렬 곱으로 키·몸무게 예측식 계산 | — |
| 03 | [Iris 데이터와 kNN](01-kNN/README.md) | 거리·다수결, 직접 구현, 분류 영역 | [MATLAB 실습](01-kNN/) |
| 04 | [군집](weeks/04-clustering.md) | 덴드로그램, k-means 중심 갱신, 군집 번호 비교 | — |
| 05 | [나이브 베이즈](weeks/05-naive-bayes.md) | 사전확률과 정규밀도를 이용한 붓꽃 분류 | — |
| 06 | [결정트리](weeks/06-decision-tree.md) | 지니 불순도, 분할 후보, 가지치기 | — |
| 08 | [분류 성능평가](weeks/08-evaluation.md) | 혼동행렬과 정확도·민감도·특이도·정밀도 | [Python 실습](202210796_%EC%9E%84%EB%8F%99%ED%98%84.py) |
| 09 | [상관·회귀분석](weeks/09-regression.md) | Auto MPG 상관분석, 최소제곱법, 단계적 선택법 | — |
| 10 | [랜덤 포레스트와 AdaBoost](weeks/10-ensemble.md) | 단일 트리와 랜덤 포레스트 비교, 부스팅의 가중치 조정 | — |
| 11 | [공분산과 PCA](week11/README.md) | 공분산 행렬 계산, 원래 특징과 주성분 비교 | [공분산 Python 실습](week11/covariance.py) |
| 12 | [퍼셉트론과 로지스틱 회귀](perceptron/README.md) | 붓꽃 50개 분류, 결정 경계, AND 문제 | [퍼셉트론 Python 실습](perceptron/iris_perceptron.py) |

주차는 Drive의 폴더와 파일명 기준입니다. 예를 들어 성능평가 자료는 Drive에서 8주차이고 PDF 표지에는 7주차로 적혀 있습니다. `01-kNN`의 `01`은 기존 저장소의 실습 순번입니다.

## 4. 실행 환경 및 방법

| 환경 | 실행할 실습 |
| --- | --- |
| MATLAB + Statistics and Machine Learning Toolbox | `01-kNN`의 스크립트. MATLAB에서 각 파일을 열고 실행합니다. |
| Python 3 | 성능평가와 퍼셉트론. 별도 패키지 없이 실행합니다. |
| Python 3 + NumPy | 공분산 계산과 NumPy 검산. |

저장소 루트에서 다음 명령으로 Python 실습을 실행합니다.

```bash
python "202210796_임동현.py"
python week11/covariance.py
python perceptron/iris_perceptron.py
```

## 5. 자료 찾는 법

각 주차 페이지에서 강의 핵심, 실습 파일의 역할, 결과를 확인할 때 볼 항목을 정리했습니다. 강의 PDF와 수업에서 받은 원본 실습 파일은 Drive의 `상명대학교 → 인공지능개론 → 강의자료 / 실습`에서 볼 수 있습니다.
