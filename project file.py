import mysql.connector

# Database Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="online_quiz"
)

cursor = db.cursor()

print("===== ONLINE QUIZ APPLICATION =====")

username = input("Enter Your Name: ")

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Delhi", "B. Mumbai", "C. Chennai", "D. Kolkata"],
        "answer": "A"
    },
    {
        "question": "Which language is used for AI?",
        "options": ["A. HTML", "B. Python", "C. CSS", "D. XML"],
        "answer": "B"
    },
    {
        "question": "Who is known as Father of Computer?",
        "options": ["A. Newton", "B. Einstein", "C. Charles Babbage", "D. Tesla"],
        "answer": "C"
    },
    {
        "question": "What does CPU stand for?",
        "options": [
            "A. Central Processing Unit",
            "B. Computer Processing Unit",
            "C. Central Program Unit",
            "D. Control Processing Unit"
        ],
        "answer": "A"
    },
    {
        "question": "Which database is commonly used with Python?",
        "options": ["A. MySQL", "B. Paint", "C. Chrome", "D. VLC"],
        "answer": "A"
    }
]

score = 0

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("Enter Your Answer: ").upper()

    if user_answer == q["answer"]:
        print("Correct Answer!")
        score += 1
    else:
        print("Wrong Answer!")

print("\n===== QUIZ COMPLETED =====")
print("Your Score:", score)

# Save Result
sql = "INSERT INTO users (username, score) VALUES (%s, %s)"
values = (username, score)

cursor.execute(sql, values)
db.commit()

print("Result Saved Successfully!")

cursor.close()
db.close()