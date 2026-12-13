def calculate_average(score1,score2,score3) :
    sum_score = (score1 + score2 + score3)/3
    return sum_score
score1 = float(input("enter your score:"))
score2 = float(input("enter your score:"))
score3 = float(input("enter your score:"))
if calculate_average(score1, score2, score3) >= 10 :
    print("you passed.")
else:
    print("you failed")