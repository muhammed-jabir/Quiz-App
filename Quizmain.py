import tkinter as tk
from tkinter import messagebox

# ------------------ Quiz Questions ------------------
questions = [
    {
        "question": "1. What is the capital of France?",
        "options": ["Paris", "London", "Rome", "Berlin"],
        "answer": "Paris",
    },
    {
        "question": "2. Which programming language is known as the backbone of web development?",
        "options": ["C++", "Python", "JavaScript", "Java"],
        "answer": "JavaScript",
    },
    {
        "question": "3. What does HTML stand for?",
        "options": [
            "Hyper Text Makeup Language",
            "Hyper Text Markup Language",
            "High Transfer Machine Language",
            "Hyperlinks Text Management Language",
        ],
        "answer": "Hyper Text Markup Language",
    },
    {
        "question": "4. Which symbol is used for comments in Python?",
        "options": ["//", "<!-- -->", "#", "/**/"],
        "answer": "#",
    },
    {
        "question": "5. Which company developed the Windows operating system?",
        "options": ["Apple", "Google", "Microsoft", "IBM"],
        "answer": "Microsoft",
    },
    {
        "question": "6. What keyword is used to define a function in Python?",
        "options": ["func", "define", "function", "def"],
        "answer": "def",
    },
    {
        "question": "7. Which planet is known as the Red Planet?",
        "options": ["Earth", "Mars", "Jupiter", "Venus"],
        "answer": "Mars",
    },
    {
        "question": "8. What does CPU stand for?",
        "options": [
            "Central Process Unit",
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Peripheral Unit",
        ],
        "answer": "Central Processing Unit",
    },
    {
        "question": "9. What data type is used to store text in Python?",
        "options": ["int", "float", "str", "bool"],
        "answer": "str",
    },
    {
        "question": "10. Which HTML tag is used to display images?",
        "options": ["<div>", "<img>", "<image>", "<src>"],
        "answer": "<img>",
    },
]

# ------------------ Main Quiz App ------------------
class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 Python Quiz App")
        self.root.geometry("600x400")
        self.root.config(bg="#1E1E1E")

        self.q_no = 0
        self.score = 0

        self.question_label = tk.Label(
            root, text="", font=("Arial", 16, "bold"), wraplength=500, fg="white", bg="#1E1E1E"
        )
        self.question_label.pack(pady=20)

        self.var = tk.StringVar()
        self.buttons = []
        for i in range(4):
            btn = tk.Radiobutton(
                root,
                text="",
                variable=self.var,
                value="",
                font=("Arial", 14),
                bg="#2C2C2C",
                fg="white",
                selectcolor="#0078D7",
                activebackground="#2C2C2C",
                width=40,
                anchor="w",
                indicatoron=0,
                padx=10,
                pady=5,
            )
            btn.pack(pady=5)
            self.buttons.append(btn)

        self.next_button = tk.Button(
            root,
            text="Next ➡️",
            command=self.next_question,
            font=("Arial", 14, "bold"),
            bg="#0078D7",
            fg="white",
            padx=15,
            pady=5,
        )
        self.next_button.pack(pady=20)

        self.load_question()

    def load_question(self):
        self.var.set("")
        q = questions[self.q_no]
        self.question_label.config(text=q["question"])

        for i in range(4):
            self.buttons[i].config(text=q["options"][i], value=q["options"][i])

    def next_question(self):
        if self.var.get() == "":
            messagebox.showwarning("Select an answer", "Please select an option before continuing!")
            return

        if self.var.get() == questions[self.q_no]["answer"]:
            self.score += 1

        self.q_no += 1
        if self.q_no < len(questions):
            self.load_question()
        else:
            messagebox.showinfo("Quiz Completed", f"🏁 You got {self.score} out of {len(questions)} correct!")
            self.root.destroy()


# ------------------ Run the App ------------------
root = tk.Tk()
app = QuizApp(root)
root.mainloop()
