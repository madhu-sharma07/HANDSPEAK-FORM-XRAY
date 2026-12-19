import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

app = ctk.CTk()
app.title("Health Awareness Assistant")
app.geometry("650x650")
app.configure(fg_color="#FFF5F7")

answers = {}

questions = [
    "How are you feeling today?",
    "How has your sleep been?",
    "How is your energy level?",
    "How has your mood been?",
    "Are you experiencing any discomfort?"
]

options = [
    ["Good", "Okay", "Not good"],
    ["Good", "Average", "Poor"],
    ["High", "Normal", "Low"],
    ["Happy", "Neutral", "Sad or stressed"],
    ["No", "A little", "Yes"]
]

current_question = 0
selected_answers = []

title = ctk.CTkLabel(
    app,
    text="HEALTH AWARENESS ASSISTANT",
    font=("Arial", 23, "bold"),
    text_color="#422C3B"
)
title.pack(pady=(30, 10))

subtitle = ctk.CTkLabel(
    app,
    text="Let's understand how you are feeling today.",
    font=("Arial", 14),
    text_color="#8E7885"
)
subtitle.pack(pady=5)

question_label = ctk.CTkLabel(
    app,
    text="",
    font=("Arial", 19, "bold"),
    text_color="#422C3B",
    wraplength=500
)
question_label.pack(pady=35)

answer_var = ctk.StringVar(value="")

answer_menu = ctk.CTkOptionMenu(
    app,
    variable=answer_var,
    values=options[0],
    width=260,
    fg_color="#A85782",
    button_color="#874365"
)
answer_menu.pack(pady=15)

progress_label = ctk.CTkLabel(
    app,
    text="Question 1 of 5",
    font=("Arial", 12),
    text_color="#8E7885"
)
progress_label.pack(pady=10)


def show_question():
    question_label.configure(
        text=questions[current_question]
    )

    answer_var.set(options[current_question][0])

    answer_menu.configure(
        values=options[current_question]
    )

    progress_label.configure(
        text=f"Question {current_question + 1} of 5"
    )


def next_question():
    global current_question

    selected_answers.append(answer_var.get())

    if current_question < len(questions) - 1:
        current_question += 1
        show_question()
    else:
        show_result()


def show_result():
    answer_menu.pack_forget()
    next_button.pack_forget()
    question_label.pack_forget()
    progress_label.pack_forget()

    result_title = ctk.CTkLabel(
        app,
        text="YOUR WELLNESS SUMMARY",
        font=("Arial", 21, "bold"),
        text_color="#422C3B"
    )
    result_title.pack(pady=25)

    summary = ""

    for question, answer in zip(questions, selected_answers):
        summary += f"{question}\nAnswer: {answer}\n\n"

    result = ctk.CTkLabel(
        app,
        text=summary,
        font=("Arial", 13),
        text_color="#422C3B",
        justify="left",
        wraplength=530
    )
    result.pack(padx=30, pady=10)

    note = ctk.CTkLabel(
        app,
        text=(
            "This is general wellness information, not a medical "
            "assessment or diagnosis. If you feel unwell or worried, "
            "talk to a trusted adult or healthcare professional."
        ),
        font=("Arial", 12),
        text_color="#A85782",
        wraplength=530
    )
    note.pack(padx=25, pady=20)


next_button = ctk.CTkButton(
    app,
    text="Next",
    command=next_question,
    width=180,
    height=40,
    fg_color="#648F78",
    hover_color="#4D765F"
)
next_button.pack(pady=30)

show_question()

app.mainloop()