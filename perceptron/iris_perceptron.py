"""
붓꽃 50개로 퍼셉트론을 학습하는 실습.

수업의 iris_perceptron.py를 바탕으로, 기존 10개에 40개를 추가했다.
엑셀 과제의 '붓꽃 분류' 시트와 같은 표본과 순서를 사용한다.
데이터를 코드에 넣어 두었으므로 외부 패키지 설치 없이 실행할 수 있다.

    python iris_perceptron.py
"""

from __future__ import annotations

# ---------------------------------------------------------------------------
# 1. 데이터 (원본 번호, 품종, 꽃받침 길이·너비, 꽃잎 길이·너비 각각 cm)
# ---------------------------------------------------------------------------

FEATURE_NAMES = ("SL", "SW", "PL", "PW")

# Fisher Iris (scikit-learn load_iris)의 1~25번과 51~75번이다.
# 앞의 10개는 수업 예제 순서이고, 그 뒤에 남은 표본을 원본 번호순으로 붙였다.
# 데이터 출처 https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html
RAW_DATA = [
    ( 1, 'setosa'    , 5.1, 3.5, 1.4, 0.2),
    ( 2, 'setosa'    , 4.9, 3.0, 1.4, 0.2),
    ( 3, 'setosa'    , 4.7, 3.2, 1.3, 0.2),
    ( 5, 'setosa'    , 5.0, 3.6, 1.4, 0.2),
    ( 6, 'setosa'    , 5.4, 3.9, 1.7, 0.4),
    (51, 'versicolor', 7.0, 3.2, 4.7, 1.4),
    (52, 'versicolor', 6.4, 3.2, 4.5, 1.5),
    (53, 'versicolor', 6.9, 3.1, 4.9, 1.5),
    (54, 'versicolor', 5.5, 2.3, 4.0, 1.3),
    (55, 'versicolor', 6.5, 2.8, 4.6, 1.5),
    ( 4, 'setosa'    , 4.6, 3.1, 1.5, 0.2),
    ( 7, 'setosa'    , 4.6, 3.4, 1.4, 0.3),
    ( 8, 'setosa'    , 5.0, 3.4, 1.5, 0.2),
    ( 9, 'setosa'    , 4.4, 2.9, 1.4, 0.2),
    (10, 'setosa'    , 4.9, 3.1, 1.5, 0.1),
    (11, 'setosa'    , 5.4, 3.7, 1.5, 0.2),
    (12, 'setosa'    , 4.8, 3.4, 1.6, 0.2),
    (13, 'setosa'    , 4.8, 3.0, 1.4, 0.1),
    (14, 'setosa'    , 4.3, 3.0, 1.1, 0.1),
    (15, 'setosa'    , 5.8, 4.0, 1.2, 0.2),
    (16, 'setosa'    , 5.7, 4.4, 1.5, 0.4),
    (17, 'setosa'    , 5.4, 3.9, 1.3, 0.4),
    (18, 'setosa'    , 5.1, 3.5, 1.4, 0.3),
    (19, 'setosa'    , 5.7, 3.8, 1.7, 0.3),
    (20, 'setosa'    , 5.1, 3.8, 1.5, 0.3),
    (21, 'setosa'    , 5.4, 3.4, 1.7, 0.2),
    (22, 'setosa'    , 5.1, 3.7, 1.5, 0.4),
    (23, 'setosa'    , 4.6, 3.6, 1.0, 0.2),
    (24, 'setosa'    , 5.1, 3.3, 1.7, 0.5),
    (25, 'setosa'    , 4.8, 3.4, 1.9, 0.2),
    (56, 'versicolor', 5.7, 2.8, 4.5, 1.3),
    (57, 'versicolor', 6.3, 3.3, 4.7, 1.6),
    (58, 'versicolor', 4.9, 2.4, 3.3, 1.0),
    (59, 'versicolor', 6.6, 2.9, 4.6, 1.3),
    (60, 'versicolor', 5.2, 2.7, 3.9, 1.4),
    (61, 'versicolor', 5.0, 2.0, 3.5, 1.0),
    (62, 'versicolor', 5.9, 3.0, 4.2, 1.5),
    (63, 'versicolor', 6.0, 2.2, 4.0, 1.0),
    (64, 'versicolor', 6.1, 2.9, 4.7, 1.4),
    (65, 'versicolor', 5.6, 2.9, 3.6, 1.3),
    (66, 'versicolor', 6.7, 3.1, 4.4, 1.4),
    (67, 'versicolor', 5.6, 3.0, 4.5, 1.5),
    (68, 'versicolor', 5.8, 2.7, 4.1, 1.0),
    (69, 'versicolor', 6.2, 2.2, 4.5, 1.5),
    (70, 'versicolor', 5.6, 2.5, 3.9, 1.1),
    (71, 'versicolor', 5.9, 3.2, 4.8, 1.8),
    (72, 'versicolor', 6.1, 2.8, 4.0, 1.3),
    (73, 'versicolor', 6.3, 2.5, 4.9, 1.5),
    (74, 'versicolor', 6.1, 2.8, 4.7, 1.2),
    (75, 'versicolor', 6.4, 2.9, 4.3, 1.3),
]

LABEL_OF = {"setosa": -1, "versicolor": +1}


def load_data(feature_idx=(0, 1, 2, 3)):
    """선택한 특징과 정답, 품종, Iris 원본 번호를 반환한다."""
    features, labels, names, numbers = [], [], [], []
    for number, species, *values in RAW_DATA:
        features.append([values[i] for i in feature_idx])
        labels.append(LABEL_OF[species])
        names.append(species)
        numbers.append(number)
    return features, labels, names, numbers


# ---------------------------------------------------------------------------
# 2. 퍼셉트론
# ---------------------------------------------------------------------------


class Perceptron:
    """s = w·x + b 를 계산하고 계단 함수로 -1 / +1 을 내놓는 퍼셉트론."""

    def __init__(self, n_features: int, lr: float = 0.01):
        # 엑셀 실습과 같은 초기값으로 시작한다.
        self.w = [0.0] * n_features
        self.b = 0.0
        self.lr = lr
        self.history: list[int] = []  # 에폭마다 틀린 개수

    # --- 앞 절반: 선형회귀와 같은 부분 -------------------------------------
    def net_input(self, x) -> float:
        """가중합 s = ω₁x₁ + ... + ωₙxₙ + b"""
        score = sum(wi * xi for wi, xi in zip(self.w, x)) + self.b
        # 이 실습에서는 엑셀과 같이 0 근처의 부동소수점 오차를 정리한다.
        return round(score, 12)

    # --- 뒤 절반: 활성화 함수 ---------------------------------------------
    @staticmethod
    def step(s: float) -> int:
        """계단 함수. s >= 0 이면 +1, 아니면 -1"""
        return 1 if s >= 0 else -1

    def predict(self, x) -> int:
        return self.step(self.net_input(x))

    # --- 학습 --------------------------------------------------------------
    def fit(self, features, labels, epochs: int = 50, verbose: bool = True):
        """퍼셉트론 학습 규칙으로 w, b 를 수정한다.

            틀렸을 때만:  w ← w + η(t - y)x ,  b ← b + η(t - y)
            맞혔으면 t - y = 0 이라 아무것도 바뀌지 않는다.
        """
        self.history.clear()
        for epoch in range(1, epochs + 1):
            errors = 0
            for x, target in zip(features, labels):
                prediction = self.predict(x)
                delta = self.lr * (target - prediction)
                if delta != 0.0:  # 틀린 경우에만 수정
                    self.w = [weight + delta * value for weight, value in zip(self.w, x)]
                    self.b += delta
                    errors += 1
            self.history.append(errors)

            if verbose:
                print(f"  에폭 {epoch:3d}  |  틀린 개수 {errors}  |  "
                      f"w = [{', '.join(f'{v:+.3f}' for v in self.w)}]  b = {self.b:+.3f}")

            if errors == 0:  # 멈춤 조건: 전부 맞히면 더 고칠 것이 없다
                if verbose:
                    print(f"  → {epoch} 에폭 만에 수렴")
                return self
        if verbose:
            print("  → 최대 에폭까지 오분류가 남았다.")
        return self

    def accuracy(self, features, labels) -> float:
        correct = sum(self.predict(x) == target for x, target in zip(features, labels))
        return correct / len(labels)


# ---------------------------------------------------------------------------
# 3. 출력 도우미
# ---------------------------------------------------------------------------


def print_table(model: Perceptron, features, labels, names, numbers, feature_idx):
    feature_header = " ".join(f"{FEATURE_NAMES[i]:>5}" for i in feature_idx)
    print(f"{'Iris':>4}  {'Species':<11} {feature_header} {'Score':>8} {'Pred':>5} {'True':>5} {'OK':>3}")
    for number, name, x, target in zip(numbers, names, features, labels):
        score = model.net_input(x)
        prediction = model.step(score)
        feature_values = " ".join(f"{value:5.1f}" for value in x)
        match = "O" if prediction == target else "X"
        print(f"{number:4}  {name:11} {feature_values} {score:+8.3f} {prediction:+5d} {target:+5d} {match:>3}")


def print_equation(model: Perceptron, feature_idx):
    terms = " + ".join(
        f"({model.w[k]:+.3f})·{FEATURE_NAMES[i]}"
        for k, i in enumerate(feature_idx)
    )
    print(f"  s(x) = {terms} + ({model.b:+.3f})")
    print("  s(x) >= 0 이면 versicolor, s(x) < 0 이면 setosa")


# ---------------------------------------------------------------------------
# 4. 실행
# ---------------------------------------------------------------------------


def run(feature_idx, title, lr=0.01, epochs=50):
    print("=" * 78)
    print(title)
    print("=" * 78)

    features, labels, names, numbers = load_data(feature_idx)
    model = Perceptron(n_features=len(feature_idx), lr=lr)

    print(f"\n[학습]  학습률 η = {lr},  최대 에폭 = {epochs}")
    model.fit(features, labels, epochs=epochs)

    print("\n[학습된 결정식]")
    print_equation(model, feature_idx)

    print("\n[각 샘플의 결과]")
    print_table(model, features, labels, names, numbers, feature_idx)

    accuracy = model.accuracy(features, labels)
    correct = round(accuracy * len(labels))
    print(f"\n[학습 데이터 정확도] {accuracy:.1%} ({correct}/{len(labels)})")
    print()
    return model


def main():
    print("붓꽃 50개 (Setosa 25개, Versicolor 25개)")
    # (1) 특징 4개를 모두 사용
    model = run(
        feature_idx=(0, 1, 2, 3),
        title="붓꽃 퍼셉트론 — 특징 4개 (SL, SW, PL, PW)",
        lr=0.01,
    )

    # (2) 꽃잎 특징 2개만 사용
    run(
        feature_idx=(2, 3),
        title="붓꽃 퍼셉트론 — 꽃잎 정보 2개만 (PL, PW)",
        lr=0.01,
    )

    # (3) 꽃받침 특징 2개만 사용
    run(
        feature_idx=(0, 1),
        title="붓꽃 퍼셉트론 — 꽃받침 정보 2개만 (SL, SW)",
        lr=0.01,
    )

    # (4) 학습이 끝난 모델로 새 꽃을 판정해 본다
    print("=" * 78)
    print("새로운 꽃 판정하기 (특징 4개 모델)")
    print("=" * 78)
    new_flowers = [
        ("A", [5.2, 3.4, 1.5, 0.2]),
        ("B", [6.3, 2.9, 4.4, 1.4]),
        ("C", [5.8, 3.0, 3.0, 0.9]),
    ]
    for label, x in new_flowers:
        s = model.net_input(x)
        y = model.step(s)
        species = "versicolor" if y > 0 else "setosa"
        print(f"  꽃 {label}  {x}  →  s = {s:+.3f}  →  {species}")
    print()


if __name__ == "__main__":
    main()
