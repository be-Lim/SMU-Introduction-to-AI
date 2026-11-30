import numpy as np


def print_covariance(data, ddof, show_centered=False):
    mean = data.mean(axis=0)
    centered = data - mean
    n = data.shape[0]

    # ddof=0이면 n, ddof=1이면 n-1로 나눈다.
    covariance = (centered.T @ centered) / (n - ddof)
    numpy_covariance = np.cov(data, rowvar=False, ddof=ddof)

    print("각 열의 평균:", mean)
    if show_centered:
        print("\n평균을 뺀 데이터:")
        print(centered)

    matrix_name = "표본 공분산 행렬" if ddof == 1 else "공분산 행렬"
    print(f"\n{matrix_name}:")
    print(covariance)

    print(f"\n분산(x1) = {covariance[0, 0]:.4f}")
    print(f"분산(x2) = {covariance[1, 1]:.4f}")
    print(f"공분산(x1, x2) = {covariance[0, 1]:.4f}")
    print("NumPy 결과와 일치:", np.allclose(covariance, numpy_covariance))


if __name__ == "__main__":
    np.set_printoptions(precision=4, floatmode="fixed", suppress=True)

    # 실습 1의 관측값은 엑셀의 D6:D15, H6:H15에서 가져왔다.
    data1 = np.array([
        [1.4, 0.2],
        [1.4, 0.2],
        [1.3, 0.2],
        [1.5, 0.2],
        [1.4, 0.2],
        [1.7, 0.4],
        [1.4, 0.3],
        [1.5, 0.2],
        [1.4, 0.2],
        [1.5, 0.1],
    ])

    data2 = np.array([
        [1, 2],
        [2, 6],
        [3, 9],
        [5, 12],
    ], dtype=float)

    print("[실습 1] 공분산 행렬 (12페이지)")
    print_covariance(data1, ddof=0, show_centered=True)

    print("\n[실습 2] 표본 공분산 행렬 (14페이지)")
    print_covariance(data2, ddof=1)
