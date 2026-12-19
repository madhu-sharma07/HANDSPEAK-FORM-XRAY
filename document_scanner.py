
import customtkinter as ctk
import pytesseract
from PIL import Image
from tkinter import filedialog, messagebox

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("HANDSPEAK - Document Scanner")
app.geometry("750x600")

title = ctk.CTkLabel(
    app,
    text="DOCUMENT SCANNER",
    font=("Arial", 26, "bold")
)
title.pack(pady=20)

result_box = ctk.CTkTextbox(
    app,
    width=650,
    height=350,
    font=("Arial", 15)
)
result_box.pack(pady=20)

def scan_document():
    file_path = filedialog.askopenfilename(
        title="Select Document Image",
        filetypes=[
            ("Image files", "*.png *.jpg *.jpeg *.bmp")
        ]
    )

    if not file_path:
        return

    try:
        image = Image.open(file_path)
        extracted_text = pytesseract.image_to_string(image)

        result_box.delete("1.0", "end")

        if extracted_text.strip():
            result_box.insert("1.0", extracted_text)
        else:
            result_box.insert("1.0", "No text detected. Try a clearer image.")

    except Exception as error:
        messagebox.showerror("Scanner Error", str(error))


scan_button = ctk.CTkButton(
    app,
    text="UPLOAD AND SCAN DOCUMENT",
    command=scan_document,
    width=300,
    height=50
)
scan_button.pack(pady=10)

app.mainloop()
