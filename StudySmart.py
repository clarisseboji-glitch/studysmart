# StudySmart - Subject Revision Planner
# MYP 4A Design ePortfolio - Clarisse Boji

revision_data = {
    "Mathematics": [
        {"topic": "Linear Equations", "completed": True},
        {"topic": "Cent Stamp Word Problems", "completed": False},
    ],
    "Sciences": [
        {"topic": "Cell Organelles", "completed": False},
    ],
}

quiz_bank = {
    "Mathematics": [
        {"q": "If 3x + 5 = 20, what is the value of x?",
         "options": ["3", "5", "15", "25"], "ans": "B"},
        {"q": "What is 12 ÷ 3?",
         "options": ["2", "3", "4", "6"], "ans": "C"},
        {"q": "Solve: x - 7 = 4.",
         "options": ["3", "7", "11", "14"], "ans": "C"},
    ],
    "Sciences": [
        {"q": "Which organelle controls the activities of a cell?",
         "options": ["Nucleus", "Ribosome", "Vacuole", "Cell wall"], "ans": "A"},
        {"q": "Which organelle releases energy during respiration?",
         "options": ["Chloroplast", "Mitochondrion", "Nucleus", "Membrane"], "ans": "B"},
        {"q": "What surrounds the cell and controls what enters and leaves?",
         "options": ["Cytoplasm", "Cell wall", "Cell membrane", "Nucleus"], "ans": "C"},
    ],
}

def get_valid_int(prompt, min_v, max_v):
    """Ask again until the user enters an integer in the required range."""
    while True:
        try:
            value = int(input(prompt))
            if min_v <= value <= max_v:
                return value
            print(f"Please enter a number from {min_v} to {max_v}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def add_subject(data):
    subject = input("Enter subject name: ").strip()
    if not subject:
        print("Subject name cannot be blank.")
    elif subject in data:
        print("This subject already exists.")
    else:
        data[subject] = []
        print(f'Subject "{subject}" added successfully.')

def choose_subject(data, prompt="Choose a subject number: "):
    if not data:
        print("No subjects have been added yet.")
        return None
    names = list(data.keys())
    for index, name in enumerate(names, start=1):
        print(f"{index}. {name}")
    choice = get_valid_int(prompt, 1, len(names))
    return names[choice - 1]

def add_topic(data):
    if not data:
        print("Add a subject before adding a topic.")
        return
    subject = choose_subject(data)
    topic = input("Enter revision topic: ").strip()
    if not topic:
        print("Topic name cannot be blank.")
        return
    if any(item["topic"].casefold() == topic.casefold() for item in data[subject]):
        print("This topic already exists in that subject.")
        return
    data[subject].append({"topic": topic, "completed": False})
    print(f'Topic "{topic}" added to {subject} [To Revise].')

def calculate_progress(topics):
    total = len(topics)
    completed = sum(1 for item in topics if item["completed"])
    percentage = round((completed / total) * 100, 1) if total else 0.0
    return completed, total, percentage

def view_topics_and_progress(data):
    if not data:
        print("No subjects or topics to display.")
        return
    print("\n1. All topics\n2. To Revise only")
    view_choice = get_valid_int("Choose a view (1-2): ", 1, 2)
    overall_done = 0
    overall_total = 0
    print("\n=== YOUR REVISION TOPICS ===")
    for subject, topics in data.items():
        done, total, percent = calculate_progress(topics)
        overall_done += done
        overall_total += total
        print(f"\nSubject: {subject} ({done}/{total} completed - {percent:.1f}%)")
        shown = 0
        for number, item in enumerate(topics, start=1):
            if view_choice == 1 or not item["completed"]:
                status = "Completed" if item["completed"] else "To Revise"
                print(f"{number}. {item['topic']} [{status}]")
                shown += 1
        if shown == 0 and view_choice == 2:
            print("No topics left to revise.")
    overall_percent = round((overall_done / overall_total) * 100, 1) if overall_total else 0.0
    print(f"\nOVERALL PROGRESS: {overall_done} / {overall_total} topics ({overall_percent:.1f}%)")

def mark_topic_completed(data):
    incomplete = []
    for subject, topics in data.items():
        for topic_index, item in enumerate(topics):
            if not item["completed"]:
                incomplete.append((subject, topic_index, item["topic"]))
    if not incomplete:
        print("There are no topics left to mark as completed.")
        return
    print("\n=== SELECT TOPIC TO MARK COMPLETED ===")
    for number, (subject, _, topic) in enumerate(incomplete, start=1):
        print(f"{number}. {subject} - {topic}")
    choice = get_valid_int("Enter topic number (0 to cancel): ", 0, len(incomplete))
    if choice == 0:
        print("No changes made.")
        return
    subject, topic_index, topic_name = incomplete[choice - 1]
    data[subject][topic_index]["completed"] = True
    print(f'Updated! "{topic_name}" is now marked [Completed].')

def run_mini_quiz(bank):
    if not bank:
        print("No quizzes are available.")
        return
    subject_names = list(bank.keys())
    for index, name in enumerate(subject_names, start=1):
        print(f"{index}. {name}")
    choice = get_valid_int("Choose a quiz subject: ", 1, len(subject_names))
    subject = subject_names[choice - 1]
    questions = bank[subject]
    score = 0
    print(f"\n=== SUBJECT MINI-QUIZ: {subject.upper()} ===")
    for number, question in enumerate(questions, start=1):
        print(f"Q{number}. {question['q']}")
        for letter, option in zip("ABCD", question["options"]):
            print(f"{letter}) {option}", end="  ")
        print()
        answer = input("Your answer (A-D): ").strip().upper()
        while answer not in ["A", "B", "C", "D"]:
            print("Please enter A, B, C or D.")
            answer = input("Your answer (A-D): ").strip().upper()
        if answer == question["ans"]:
            print("Correct! Well done.")
            score += 1
        else:
            print(f"Not quite. The correct answer is {question['ans']}.")
    percentage = round((score / len(questions)) * 100, 1) if questions else 0.0
    print(f"\nQuiz Complete! Your Score: {score} / {len(questions)} ({percentage:.1f}%)")
    print("Returning to main menu...")

def main():
    running = True
    while running:
        print("\n=============================================")
        print("       STUDYSMART - REVISION PLANNER")
        print("=============================================")
        print("1. Add a subject")
        print("2. Add a revision topic to a subject")
        print("3. View topics & progress")
        print("4. Mark a topic as completed")
        print("5. Take a mini-quiz")
        print("6. Exit")
        choice = get_valid_int("Enter your choice (1-6): ", 1, 6)
        if choice == 1:
            add_subject(revision_data)
        elif choice == 2:
            add_topic(revision_data)
        elif choice == 3:
            view_topics_and_progress(revision_data)
        elif choice == 4:
            mark_topic_completed(revision_data)
        elif choice == 5:
            run_mini_quiz(quiz_bank)
        elif choice == 6:
            print("Goodbye! Keep revising.")
            running = False

if __name__ == "__main__":
    main()
