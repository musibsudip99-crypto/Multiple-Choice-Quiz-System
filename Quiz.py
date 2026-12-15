quiz = {
    "1. Which data structure uses LIFO?\nA. Queue  B. Stack  C. Linked List  D. Tree": "B",
    "2. Time complexity of binary search?\nA. O(n)  B. O(n^2)  C. O(log n)  D. O(1)": "C",
    "3. Keyword to define a function in Python?\nA. func  B. define  C. function  D. def": "D",
    "4. Protocol used to transfer web pages?\nA. HTTP  B. FTP  C. SMTP  D. SSH": "A",
    "5. What does SQL stand for?\nA. Structured Question Language  B. Simple Query Language\nC. Structured Query Language  D. Standard Query Logic": "C",
}

while True:
    # Requirement: Optional negative marking
    neg_mark = input("\nEnable negative marking (-1 for wrong answers)? (Y/N): ").strip().upper() == "Y"

    marks = 0
    correct = 0
    incorrect = 0
    responses = []  # List to store each question and result

    for question in quiz:
        print("\n" + question)

        # Requirement: Validate input without deducting marks for typos
        while True:
            user_ans = input("Your answer (A/B/C/D): ").strip().upper()
            if user_ans in ("A", "B", "C", "D"):
                break
            print("Invalid option! Please enter A, B, C, or D.")

        # Directly check against the hardcoded dictionary value
        if user_ans == quiz[question]:
            marks += 4
            correct += 1
            print("Correct! (+4)")
            responses.append(question + "\nYour Answer: " + user_ans + " | Correct Answer: " + quiz[question] + " (Correct)")
        else:
            incorrect += 1
            if neg_mark:
                marks -= 1
                print("Incorrect! (-1)")
            else:
                print("Incorrect! (0)")
            responses.append(question + "\nYour Answer: " + user_ans + " | Correct Answer: " + quiz[question] + " (Wrong)")

        print("Correct Answer:", quiz[question]
                print("Correct Answer:", quiz[question])

    max_marks = len(quiz) * 4
    percentage = max(0.0, (marks / max_marks) * 100)

    if percentage >= 80:
        result = "Excellent!"
    elif percentage >= 50:
        result = "Good job!"
    else:
        result = "Needs improvement."

    # Final Output
    print("\n--- QUIZ SUMMARY ---")
    for item in responses:
        print(item)
        print("-" * 40)

    print("Correct:", correct, "| Incorrect:", incorrect)
    print("Final Score:", marks, "/", max_marks, "| Percentage:", f"{percentage:.2f}", "%")
    print("Message:", result)

    if input("\nPlay again? (Y/N): ").strip().upper() != "Y":
        print("Thanks for playing!")
        break
