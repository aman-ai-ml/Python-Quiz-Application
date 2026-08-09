import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os
from datetime import datetime


# ==========================================================
# QUESTIONS
# ==========================================================

QUESTIONS = [
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["function", "define", "def", "func"],
        "answer": "def"
    },
    {
        "question": "Which data type stores True or False values?",
        "options": ["int", "bool", "float", "str"],
        "answer": "bool"
    },
    {
        "question": "Which function is used to take input from the user?",
        "options": ["input()", "print()", "scan()", "get()"],
        "answer": "input()"
    },
    {
        "question": "What is the output of len('Python')?",
        "options": ["5", "6", "7", "Error"],
        "answer": "6"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/* */", "--"],
        "answer": "#"
    },
    {
        "question": "Which collection stores key-value pairs?",
        "options": ["List", "Tuple", "Dictionary", "Set"],
        "answer": "Dictionary"
    },
    {
        "question": "Which operator is used for exponentiation in Python?",
        "options": ["^", "**", "//", "%"],
        "answer": "**"
    },
    {
        "question": "Which loop is used to iterate over a sequence?",
        "options": ["switch", "case", "for", "goto"],
        "answer": "for"
    },
    {
        "question": "What does CPU stand for?",
        "options": [
            "Central Processing Unit",
            "Computer Processing Unit",
            "Central Program Utility",
            "Control Processing Unit"
        ],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which memory loses data when power is turned off?",
        "options": ["ROM", "SSD", "RAM", "Hard Disk"],
        "answer": "RAM"
    },
    {
        "question": "Which of the following is an operating system?",
        "options": ["Python", "Windows", "Google", "Intel"],
        "answer": "Windows"
    },
    {
        "question": "What does WWW stand for?",
        "options": [
            "World Wide Web",
            "World Web Wide",
            "Wide World Web",
            "Web World Wide"
        ],
        "answer": "World Wide Web"
    },
    {
        "question": "Which device is mainly used to type text?",
        "options": ["Monitor", "Mouse", "Keyboard", "Printer"],
        "answer": "Keyboard"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Mars", "Venus", "Jupiter"],
        "answer": "Mars"
    },
    {
        "question": "What is 15 + 27?",
        "options": ["40", "41", "42", "43"],
        "answer": "42"
    }
]


HIGH_SCORE_FILE = "high_scores.json"


# ==========================================================
# QUIZ APPLICATION
# ==========================================================

class QuizApp:

    def __init__(self, root):

        self.root = root

        self.root.title("Quiz Application")

        self.root.geometry("900x650")

        self.root.minsize(800, 580)

        self.root.configure(bg="#F4F7FB")


        # COLORS

        self.primary = "#3B5BDB"

        self.primary_dark = "#304AC0"

        self.background = "#F4F7FB"

        self.card = "#FFFFFF"

        self.text = "#202938"

        self.grey = "#6B7280"

        self.green = "#198754"

        self.red = "#DC3545"


        # QUIZ VARIABLES

        self.player_name = ""

        self.quiz_questions = []

        self.current_question = 0

        self.score = 0

        self.answer_var = tk.StringVar()

        self.review_answers = []


        self.show_home()


    # ======================================================
    # GENERAL FUNCTIONS
    # ======================================================

    def clear_screen(self):

        for widget in self.root.winfo_children():

            widget.destroy()


    def create_header(self, title, subtitle=""):

        header = tk.Frame(

            self.root,

            bg=self.primary,

            height=105

        )

        header.pack(fill="x")

        header.pack_propagate(False)


        tk.Label(

            header,

            text=title,

            font=("Segoe UI", 25, "bold"),

            bg=self.primary,

            fg="white"

        ).pack(

            pady=(18, 2)

        )


        if subtitle:

            tk.Label(

                header,

                text=subtitle,

                font=("Segoe UI", 10),

                bg=self.primary,

                fg="#E8ECFF"

            ).pack()


    def button(

        self,

        parent,

        text,

        command,

        primary=True

    ):

        if primary:

            bg = self.primary

            fg = "white"

        else:

            bg = "#E9EDF6"

            fg = self.text


        return tk.Button(

            parent,

            text=text,

            command=command,

            bg=bg,

            fg=fg,

            activebackground=self.primary_dark,

            activeforeground="white",

            relief="flat",

            cursor="hand2",

            font=("Segoe UI", 10, "bold"),

            padx=18,

            pady=10

        )


    # ======================================================
    # HOME PAGE
    # ======================================================

    def show_home(self):

        self.clear_screen()


        self.create_header(

            "Quiz Application",

            "Test your knowledge and improve your score"

        )


        card = tk.Frame(

            self.root,

            bg=self.card

        )


        card.pack(

            fill="both",

            expand=True,

            padx=55,

            pady=35

        )


        tk.Label(

            card,

            text="Welcome!",

            font=("Segoe UI", 25, "bold"),

            bg=self.card,

            fg=self.text

        ).pack(

            pady=(40, 8)

        )


        tk.Label(

            card,

            text="Enter your name and choose the number of questions.",

            font=("Segoe UI", 11),

            bg=self.card,

            fg=self.grey

        ).pack(

            pady=(0, 30)

        )


        # NAME

        tk.Label(

            card,

            text="Student Name",

            font=("Segoe UI", 11, "bold"),

            bg=self.card

        ).pack()


        self.name_entry = tk.Entry(

            card,

            width=32,

            justify="center",

            font=("Segoe UI", 12)

        )


        self.name_entry.pack(

            ipady=7,

            pady=(7, 22)

        )


        # NUMBER OF QUESTIONS

        tk.Label(

            card,

            text="Number of Questions",

            font=("Segoe UI", 11, "bold"),

            bg=self.card

        ).pack()


        self.question_count = ttk.Combobox(

            card,

            values=[

                str(i)

                for i in range(

                    1,

                    len(QUESTIONS) + 1

                )

            ],

            state="readonly",

            width=29,

            font=("Segoe UI", 11)

        )


        self.question_count.set("5")


        self.question_count.pack(

            ipady=5,

            pady=(7, 30)

        )


        buttons = tk.Frame(

            card,

            bg=self.card

        )


        buttons.pack()


        self.button(

            buttons,

            "Start Quiz",

            self.start_quiz

        ).grid(

            row=0,

            column=0,

            padx=8

        )


        self.button(

            buttons,

            "High Scores",

            self.show_high_scores,

            False

        ).grid(

            row=0,

            column=1,

            padx=8

        )


        self.button(

            buttons,

            "Quiz Rules",

            self.show_rules,

            False

        ).grid(

            row=0,

            column=2,

            padx=8

        )


    # ======================================================
    # START QUIZ
    # ======================================================

    def start_quiz(self):

        name = self.name_entry.get().strip()


        # INPUT VALIDATION

        if name == "":

            messagebox.showwarning(

                "Invalid Input",

                "Please enter your name."

            )

            return


        if not name.replace(" ", "").isalpha():

            messagebox.showwarning(

                "Invalid Name",

                "Name should contain letters only."

            )

            return


        try:

            count = int(

                self.question_count.get()

            )

        except ValueError:

            messagebox.showwarning(

                "Error",

                "Select the number of questions."

            )

            return


        self.player_name = name


        # RANDOM QUESTIONS

        self.quiz_questions = random.sample(

            QUESTIONS,

            count

        )


        self.current_question = 0

        self.score = 0

        self.review_answers = []


        self.show_quiz()


    # ======================================================
    # QUIZ SCREEN
    # ======================================================

    def show_quiz(self):

        self.clear_screen()


        self.create_header(

            "Quiz Started",

            "Student: " + self.player_name

        )


        # TOP STATUS

        top = tk.Frame(

            self.root,

            bg=self.background

        )


        top.pack(

            fill="x",

            padx=50,

            pady=(20, 0)

        )


        self.question_number = tk.Label(

            top,

            bg=self.background,

            fg=self.text,

            font=("Segoe UI", 10, "bold")

        )


        self.question_number.pack(

            side="left"

        )


        self.score_label = tk.Label(

            top,

            bg=self.background,

            fg=self.primary,

            font=("Segoe UI", 10, "bold")

        )


        self.score_label.pack(

            side="right"

        )


        # PROGRESS BAR

        self.progress = ttk.Progressbar(

            self.root,

            maximum=len(

                self.quiz_questions

            )

        )


        self.progress.pack(

            fill="x",

            padx=50,

            pady=(8, 0)

        )


        # QUESTION CARD

        card = tk.Frame(

            self.root,

            bg=self.card

        )


        card.pack(

            fill="both",

            expand=True,

            padx=50,

            pady=25

        )


        self.question_label = tk.Label(

            card,

            bg=self.card,

            fg=self.text,

            font=("Segoe UI", 17, "bold"),

            wraplength=750,

            justify="left"

        )


        self.question_label.pack(

            fill="x",

            padx=35,

            pady=(35, 20)

        )


        self.options_frame = tk.Frame(

            card,

            bg=self.card

        )


        self.options_frame.pack(

            fill="both",

            expand=True,

            padx=35

        )


        self.feedback = tk.Label(

            card,

            text="",

            bg=self.card,

            font=("Segoe UI", 11, "bold")

        )


        self.feedback.pack(

            pady=10

        )


        self.next_button = self.button(

            card,

            "Submit Answer",

            self.submit_answer

        )


        self.next_button.pack(

            pady=(5, 25)

        )


        self.load_question()


    # ======================================================
    # LOAD QUESTION
    # ======================================================

    def load_question(self):

        self.answer_var.set("")


        self.feedback.config(

            text=""

        )


        for widget in self.options_frame.winfo_children():

            widget.destroy()


        question = self.quiz_questions[

            self.current_question

        ]


        self.question_number.config(

            text=(

                f"Question "

                f"{self.current_question + 1}"

                f" / "

                f"{len(self.quiz_questions)}"

            )

        )


        self.score_label.config(

            text=f"Score: {self.score}"

        )


        self.progress["value"] = (

            self.current_question

        )


        self.question_label.config(

            text=question["question"]

        )


        # RANDOMIZE OPTIONS

        options = question["options"].copy()


        random.shuffle(options)


        self.option_buttons = []


        for option in options:

            radio = tk.Radiobutton(

                self.options_frame,

                text=option,

                variable=self.answer_var,

                value=option,

                bg="#F8F9FC",

                selectcolor="#E8EDFF",

                activebackground="#F8F9FC",

                font=("Segoe UI", 11),

                anchor="w",

                padx=15,

                pady=12,

                relief="solid",

                bd=1

            )


            radio.pack(

                fill="x",

                pady=6

            )


            self.option_buttons.append(

                radio

            )


        self.next_button.config(

            text="Submit Answer",

            command=self.submit_answer

        )


    # ======================================================
    # SUBMIT ANSWER
    # ======================================================

    def submit_answer(self):

        selected = self.answer_var.get()


        if selected == "":

            messagebox.showwarning(

                "Answer Required",

                "Please select an answer."

            )

            return


        question = self.quiz_questions[

            self.current_question

        ]


        correct_answer = question["answer"]


        if selected == correct_answer:

            self.score += 1


            self.feedback.config(

                text="✓ Correct Answer!",

                fg=self.green

            )


            correct = True


        else:

            self.feedback.config(

                text=(

                    "✗ Wrong Answer!  "

                    f"Correct Answer: {correct_answer}"

                ),

                fg=self.red

            )


            correct = False


        self.score_label.config(

            text=f"Score: {self.score}"

        )


        # SAVE FOR REVIEW

        self.review_answers.append(

            {

                "question":

                    question["question"],

                "selected":

                    selected,

                "correct":

                    correct_answer,

                "result":

                    correct

            }

        )


        # DISABLE ANSWERS

        for button in self.option_buttons:

            button.config(

                state="disabled"

            )


        # LAST QUESTION

        if (

            self.current_question

            ==

            len(self.quiz_questions) - 1

        ):


            self.next_button.config(

                text="View Result",

                command=self.finish_quiz

            )


        else:


            self.next_button.config(

                text="Next Question",

                command=self.next_question

            )


    # ======================================================
    # NEXT QUESTION
    # ======================================================

    def next_question(self):

        self.current_question += 1

        self.load_question()


    # ======================================================
    # FINISH QUIZ
    # ======================================================

    def finish_quiz(self):

        self.save_score()

        self.show_result()


    # ======================================================
    # RESULT SCREEN
    # ======================================================

    def show_result(self):

        self.clear_screen()


        self.create_header(

            "Quiz Completed",

            "Your result has been saved"

        )


        total = len(

            self.quiz_questions

        )


        wrong = total - self.score


        percentage = (

            self.score / total

        ) * 100


        if percentage >= 90:

            performance = "Excellent!"


        elif percentage >= 75:

            performance = "Very Good!"


        elif percentage >= 60:

            performance = "Good!"


        elif percentage >= 40:

            performance = "Keep Practicing!"


        else:

            performance = "Need More Practice!"


        card = tk.Frame(

            self.root,

            bg=self.card

        )


        card.pack(

            fill="both",

            expand=True,

            padx=60,

            pady=35

        )


        tk.Label(

            card,

            text=performance,

            bg=self.card,

            fg=self.primary,

            font=("Segoe UI", 27, "bold")

        ).pack(

            pady=(40, 10)

        )


        tk.Label(

            card,

            text=f"{percentage:.2f}%",

            bg=self.card,

            fg=self.text,

            font=("Segoe UI", 45, "bold")

        ).pack()


        tk.Label(

            card,

            text=(

                f"Correct: {self.score}      "

                f"Wrong: {wrong}      "

                f"Total: {total}"

            ),

            bg=self.card,

            fg=self.grey,

            font=("Segoe UI", 12)

        ).pack(

            pady=18

        )


        buttons = tk.Frame(

            card,

            bg=self.card

        )


        buttons.pack(

            pady=30

        )


        self.button(

            buttons,

            "Review Answers",

            self.show_review,

            False

        ).grid(

            row=0,

            column=0,

            padx=8

        )


        self.button(

            buttons,

            "High Scores",

            self.show_high_scores,

            False

        ).grid(

            row=0,

            column=1,

            padx=8

        )


        self.button(

            buttons,

            "Play Again",

            self.show_home

        ).grid(

            row=0,

            column=2,

            padx=8

        )


    # ======================================================
    # SAVE HIGH SCORE
    # ======================================================

    def save_score(self):

        scores = self.load_scores()


        total = len(

            self.quiz_questions

        )


        percentage = (

            self.score / total

        ) * 100


        new_score = {

            "name":

                self.player_name,

            "score":

                self.score,

            "total":

                total,

            "percentage":

                round(

                    percentage,

                    2

                ),

            "date":

                datetime.now().strftime(

                    "%d-%m-%Y %H:%M"

                )

        }


        scores.append(

            new_score

        )


        # HIGHEST SCORE FIRST

        scores.sort(

            key=lambda item: (

                item["percentage"],

                item["score"]

            ),

            reverse=True

        )


        with open(

            HIGH_SCORE_FILE,

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                scores[:50],

                file,

                indent=4

            )


    # ======================================================
    # LOAD SCORES
    # ======================================================

    def load_scores(self):

        if not os.path.exists(

            HIGH_SCORE_FILE

        ):

            return []


        try:

            with open(

                HIGH_SCORE_FILE,

                "r",

                encoding="utf-8"

            ) as file:


                return json.load(

                    file

                )


        except (

            json.JSONDecodeError,

            OSError

        ):

            return []


    # ======================================================
    # HIGH SCORE SCREEN
    # ======================================================

    def show_high_scores(self):

        self.clear_screen()


        self.create_header(

            "High Scores",

            "Top quiz performances"

        )


        card = tk.Frame(

            self.root,

            bg=self.card

        )


        card.pack(

            fill="both",

            expand=True,

            padx=50,

            pady=35

        )


        scores = self.load_scores()


        columns = (

            "rank",

            "name",

            "score",

            "percentage",

            "date"

        )


        table = ttk.Treeview(

            card,

            columns=columns,

            show="headings",

            height=12

        )


        table.heading(

            "rank",

            text="Rank"

        )


        table.heading(

            "name",

            text="Student Name"

        )


        table.heading(

            "score",

            text="Score"

        )


        table.heading(

            "percentage",

            text="Percentage"

        )


        table.heading(

            "date",

            text="Date"

        )


        table.column(

            "rank",

            width=70,

            anchor="center"

        )


        table.column(

            "name",

            width=180,

            anchor="center"

        )


        table.column(

            "score",

            width=100,

            anchor="center"

        )


        table.column(

            "percentage",

            width=120,

            anchor="center"

        )


        table.column(

            "date",

            width=160,

            anchor="center"

        )


        for index, item in enumerate(

            scores[:20],

            start=1

        ):


            table.insert(

                "",

                "end",

                values=(

                    index,

                    item["name"],

                    f"{item['score']}/{item['total']}",

                    f"{item['percentage']}%",

                    item["date"]

                )

            )


        table.pack(

            fill="both",

            expand=True,

            padx=25,

            pady=25

        )


        self.button(

            card,

            "Back to Home",

            self.show_home

        ).pack(

            pady=(0, 25)

        )


    # ======================================================
    # ANSWER REVIEW
    # ======================================================

    def show_review(self):

        self.clear_screen()


        self.create_header(

            "Answer Review",

            "Check your quiz answers"

        )


        canvas = tk.Canvas(

            self.root,

            bg=self.background,

            highlightthickness=0

        )


        scrollbar = ttk.Scrollbar(

            self.root,

            orient="vertical",

            command=canvas.yview

        )


        content = tk.Frame(

            canvas,

            bg=self.background

        )


        window = canvas.create_window(

            (0, 0),

            window=content,

            anchor="nw"

        )


        content.bind(

            "<Configure>",

            lambda event:

                canvas.configure(

                    scrollregion=

                    canvas.bbox("all")

                )

        )


        canvas.bind(

            "<Configure>",

            lambda event:

                canvas.itemconfig(

                    window,

                    width=event.width

                )

        )


        canvas.configure(

            yscrollcommand=

                scrollbar.set

        )


        canvas.pack(

            side="left",

            fill="both",

            expand=True

        )


        scrollbar.pack(

            side="right",

            fill="y"

        )


        for index, item in enumerate(

            self.review_answers,

            start=1

        ):


            card = tk.Frame(

                content,

                bg="white",

                bd=1,

                relief="solid"

            )


            card.pack(

                fill="x",

                padx=45,

                pady=8

            )


            if item["result"]:

                status = "✓ CORRECT"

                status_color = self.green


            else:

                status = "✗ WRONG"

                status_color = self.red


            tk.Label(

                card,

                text=(

                    f"{index}. "

                    f"{item['question']}"

                ),

                bg="white",

                fg=self.text,

                font=("Segoe UI", 11, "bold"),

                wraplength=700,

                justify="left"

            ).pack(

                anchor="w",

                padx=15,

                pady=(12, 5)

            )


            tk.Label(

                card,

                text=status,

                bg="white",

                fg=status_color,

                font=("Segoe UI", 10, "bold")

            ).pack(

                anchor="w",

                padx=15

            )


            tk.Label(

                card,

                text=(

                    "Your Answer: "

                    f"{item['selected']}"

                ),

                bg="white"

            ).pack(

                anchor="w",

                padx=15,

                pady=3

            )


            tk.Label(

                card,

                text=(

                    "Correct Answer: "

                    f"{item['correct']}"

                ),

                bg="white",

                fg=self.green

            ).pack(

                anchor="w",

                padx=15,

                pady=(0, 12)

            )


        self.button(

            content,

            "Back to Result",

            self.show_result

        ).pack(

            pady=20

        )


    # ======================================================
    # RULES
    # ======================================================

    def show_rules(self):

        self.clear_screen()


        self.create_header(

            "Quiz Rules",

            "How the application works"

        )


        card = tk.Frame(

            self.root,

            bg=self.card

        )


        card.pack(

            fill="both",

            expand=True,

            padx=55,

            pady=35

        )


        rules = [

            "Enter your name before starting.",

            "Choose the number of questions.",

            "Questions are selected randomly.",

            "Answer options are also randomized.",

            "Choose one answer for every question.",

            "Each correct answer gives 1 point.",

            "There is no negative marking.",

            "Your score and percentage are shown at the end.",

            "High scores are automatically stored in high_scores.json.",

            "You can review all answers after completing the quiz."

        ]


        tk.Label(

            card,

            text="Application Rules",

            bg=self.card,

            fg=self.text,

            font=("Segoe UI", 23, "bold")

        ).pack(

            pady=(30, 20)

        )


        for index, rule in enumerate(

            rules,

            start=1

        ):


            tk.Label(

                card,

                text=f"{index}. {rule}",

                bg=self.card,

                fg=self.text,

                font=("Segoe UI", 11),

                anchor="w"

            ).pack(

                fill="x",

                padx=85,

                pady=5

            )


        self.button(

            card,

            "Back to Home",

            self.show_home

        ).pack(

            pady=30

        )


# ==========================================================
# RUN PROGRAM
# ==========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = QuizApp(root)

    root.mainloop()