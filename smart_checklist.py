
import customtkinter as ctk
from tkinter import messagebox
import pyttsx3

ctk.set_appearance_mode("light")

app = ctk.CTk()
app.title("HANDSPEAK - Smart Document Checklist")
app.geometry("750x700")
app.configure(fg_color="#FFF5F7")
app.resizable(False, False)

documents = [
    "Identity Proof",
    "Address Proof",
    "Passport-size Photograph",
    "Education Certificate",
    "Application Form",
    "Signature"
]

variables = {}

# Heading
ctk.CTkLabel(
    app,
    text="SMART DOCUMENT CHECKLIST",
    font=("Arial", 28, "bold"),
    text_color="#422C3B"
).pack(pady=(30, 8))

ctk.CTkLabel(
    app,
    text="Keep track of the documents you have ready.",
    font=("Arial", 15),
    text_color="#8E7885"
).pack(pady=(0, 20))

# Checklist area
check_frame = ctk.CTkFrame(
    app,
    fg_color="white",
    corner_radius=18
)
check_frame.pack(padx=45, fill="x", pady=10)

for document in documents:
    variable = ctk.BooleanVar(value=False)
    variables[document] = variable

    ctk.CTkCheckBox(
        check_frame,
        text=document,
        variable=variable,
        font=("Arial", 16),
        text_color="#422C3B",
        fg_color="#A85782",
        hover_color="#874365",
        checkbox_width=23,
        checkbox_height=23
    ).pack(anchor="w", padx=35, pady=13)

# Results
result_box = ctk.CTkTextbox(
    app,
    width=620,
    height=190,
    corner_radius=15,
    fg_color="#FFFFFF",
    text_color="#422C3B",
    font=("Arial", 14)
)
result_box.pack(padx=35, pady=15)

def check_documents():
    available = []
    missing = []

    for document, variable in variables.items():
        if variable.get():
            available.append(document)
        else:
            missing.append(document)

    result_box.delete("1.0", "end")

    result_box.insert("end", "DOCUMENT CHECKLIST RESULTS\n\n")

    result_box.insert("end", "AVAILABLE DOCUMENTS:\n")
    if available:
        for item in available:
            result_box.insert("end", "✓ " + item + "\n")
    else:
        result_box.insert("end", "None selected yet.\n")

    result_box.insert("end", "\nDOCUMENTS STILL TO ARRANGE:\n")
    if missing:
        for item in missing:
            result_box.insert("end", "• " + item + "\n")
    else:
        result_box.insert("end", "All listed items are ready!\n")

    result_box.insert(
        "end",
        "\nProgress: " + str(len(available)) +
        " / " + str(len(documents))
    )

    try:
        engine = pyttsx3.init()
        if missing:
            message = "You still need to arrange: " + ", ".join(missing)
        else:
            message = "All listed documents are ready."
        engine.say(message)
        engine.runAndWait()
    except Exception:
        pass

# Button
ctk.CTkButton(
    app,
    text="CHECK MY DOCUMENTS",
    width=280,
    height=48,
    corner_radius=12,
    fg_color="#A85782",
    hover_color="#874365",
    font=("Arial", 16, "bold"),
    command=check_documents
).pack(pady=10)

ctk.CTkLabel(
    app,
    text="HANDSPEAK × FORM XRAY",
    font=("Arial", 12),
    text_color="#8E7885"
).pack(pady=8)

app.mainloop()
