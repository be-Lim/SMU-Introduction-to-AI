# =======================================
# 이진 분류 성능평가 프로그램
# TP = True Positive
# FP = False Positive
# FN = False Negative
# TN = True Negative
# =======================================

# 혼동행렬 값
TP = 450
FP = 50
FN = 50
TN = 450

# 전체 데이터 수
N= TP + FP + FN + TN

# 1. 정확도 Accuracy
accuracy = ( TP + TN ) / N

# 2. 민감도 Sensitivity / Recall
sensitivity = TP / ( TP + FN )

# 3. 특이도 Specificity
specificity = TN / ( TN + FP )

# 4. 정밀도 Precision / PPV
precision = TP / ( TP + FP )

# 5. 음성예측도 NPV
npv = TN / ( TN + FN )

# 6. F1-score
f1_score = 2 * precision * sensitivity / ( precision + sensitivity)

# 7. 오분류율 Error Rate
error_rate = ( FP + FN ) / N

print("============ 혼동행렬 =============")
print("               실제 +        실제 -")
print(f"예측 +        {TP:5d}         {FP:5d}")
print(f"예측 -        {FN:5d}         {TN:5d}")

print("\n============ 성능평가 =============")

print(f"정확도 Accuracy     : {accuracy:.2%}")
print(f"민감도 Sensitivity  : {sensitivity:.2%}")
print(f"특이도 Specificity  : {specificity:.2%}")
print(f"정밀도 Precision    : {precision:.2%}")
print(f"음성예측도 NPV      : {npv:.2%}")
print(f"F1-score            : {f1_score:.2%}")
print(f"오분류율 Error Rate : {error_rate:.2%}")

print("\n============ 오류해석 =============")

print(f"FP(False Positive) = {FP}")
print("--> 실제 음성을 양성으로 잘못 판단")
print("--> 불필요한 검사나 처치 등 '비용' 발생 가능")




= RESTART: C:\Users\dongp\OneDrive\Desktop\2026-2\6. 인공지능개론\실습\9주차\202210796_임동현.py
============ 혼동행렬 =============
               실제 +        실제 -
예측 +          450            50
예측 -           50           450

============ 성능평가 =============
정확도 Accuracy     : 90.00%
민감도 Sensitivity  : 90.00%
특이도 Specificity  : 90.00%
정밀도 Precision    : 90.00%
음성예측도 NPV      : 90.00%
F1-score            : 90.00%
오분류율 Error Rate : 10.00%

============ 오류해석 =============
FP(False Positive) = 50
--> 실제 음성을 양성으로 잘못 판단
--> 불필요한 검사나 처치 등 '비용' 발생 가능

FN(False Negative) = 50
--> 실제 양성을 음성으로 잘못 판단
--> 질병이나 이상을 놓치는 '위험' 발생 가능
print()

print(f"FN(False Negative) = {FN}")
print("--> 실제 양성을 음성으로 잘못 판단")
print("--> 질병이나 이상을 놓치는 '위험' 발생 가능")
