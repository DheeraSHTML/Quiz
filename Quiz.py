import random
score=0
print("Welcome to the beginner MATH QUIZ!")
for i in range(10):
    num1=random.randint(1,10)
    num2=random.randint(1,10)
    operator=random.choice(("+","-","*"))
    print(num1, operator, num2)
    answer=int(input("What is your answer? : "))
    if operator=="+":
        correct_answer=num1+num2
    elif operator=="-":
        correct_answer=num1-num2
    elif operator=="*":
        correct_answer=num1*num2
    if answer==correct_answer:
        print("Congrats! Correct answer!")
        score=score+1
    else:
        print("Wrong answer! Correct is", correct_answer)
    print("Your score is", score)
if score<5:
    print("Try harder next time!")
elif score>7:
    print("Great job!")
elif score>9:
    print("Excellent job!")