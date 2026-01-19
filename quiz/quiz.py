score = 0

while True:
    # Question 1
    print("Lists are mutable. True or False")
    ans1 = input("Answer: ")

    if ans1.lower() == "true":
        print("Correct!")
        score += 1
    else:
        print("Not correct! Correct answer is True.")

    print("\n1. Next")
    print("2. Exit")
    option = input("Enter your choice: ")

    if option == "2":
        print("Quiz closed")
        print("Your Score:", score)
        break

    # Question 2
    print("\nWhat is the value of the python expression 4 + 2**5 // 10?")
    ans2 = input("Answer: ")

    if ans2 == "7":
        print("Correct!")
        score += 1
    else:
        print("Not correct! Correct answer is 7.")
    
    print("\n1. Next")
    print("2. Exit")
    option = input("Enter your choice: ")
    
    if option == "2":
        print("Quiz closed")
        print("Your Score:", score)
        break

    # Question 3
    print("\nWhich arthematic opreation can't be used with stings?")
    ans3 = input("Answer: ")

    if ans3 == "-":
        print("Correct!")
        score += 1
    else:
        print("Not correct! Correct answer is -.")
    
    print("\nQuiz ended")
    print("Your Score:", score)
    break
