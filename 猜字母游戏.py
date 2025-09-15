correct_answer = "P"
remaining_chances = 3

print("=====猜字母游戏=====")

while remaining_chances > 0:
    print("剩余{}次机会，猜猜字母：".format(remaining_chances))
    answer = input().strip().upper()

    if not answer:
        print("请输入一个字母")
        continue

    if answer[0] == correct_answer:
        print("猜对了!")
        print("恭喜通关!")
        break
    elif answer[0] < correct_answer:
        print("猜小了!")
    elif answer > correct_answer:
        print("猜大了!")

    remaining_chances -= 1

if remaining_chances == 0:
    print("机会用完，正确答案是:{}".format(correct_answer))