def calculate_average(score1, score2, score3):
    average = (score1 + score2 + score3) / 3
    return average


score1 = float(input("enter your score:"))
score2 = float(input("enter your score:"))
score3 = float(input("enter your score:"))
average = calculate_average(score1, score2, score3)
print("average:",average)
if average >= 10:
    print("you passed. ")
else:
    print("you failed")