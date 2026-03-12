import random
import csv
import os

# Welcome
print("Welcome to Smart Math Quiz Game!")

# Get user name
user_name = input("Enter your name: ")

# Choose difficulty
print("\nChoose difficulty level:")
print("1. Easy (1-10)")
print("2. Medium (1-50)")
print("3. Hard (1-100)")

difficulty = input("Enter 1, 2, or 3: ")
if difficulty == "1":
    max_num = 10
elif difficulty == "2":
    max_num = 50
else:
    max_num = 100

# Number of questions
total_questions = 5
score = 0

# Function to save score
def save_score(name, score):
    file_exists = os.path.isfile("leaderboard.csv")
    with open("leaderboard.csv", "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Name", "Score"])
        writer.writerow([name, score])

# Quiz loop
for i in range(total_questions):
    num1 = random.randint(1, max_num)
    num2 = random.randint(1, max_num)
    operation = random.choice(["+", "-", "*"])

    if operation == "+":
        correct_answer = num1 + num2
    elif operation == "-":
        correct_answer = num1 - num2
    else:
        correct_answer = num1 * num2

    user_answer = int(input(f"Question {i+1}: {num1} {operation} {num2} = "))

    if user_answer == correct_answer:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer is {correct_answer}.")

# Save score
save_score(user_name, score)

# Show summary
print(f"\nQuiz Over! {user_name}, your score is {score}/{total_questions}.")

# Show leaderboard
print("\nLeaderboard:")
with open("leaderboard.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)  # skip header
    leaderboard = sorted(reader, key=lambda x: int(x[1]), reverse=True)
    for rank, entry in enumerate(leaderboard[:5], start=1):
        print(f"{rank}. {entry[0]} - {entry[1]}")