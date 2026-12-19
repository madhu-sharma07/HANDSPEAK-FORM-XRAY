
import re
import tkinter as tk
from tkinter import filedialog
from PIL import Image
import pytesseract
import pyttsx3

# Initialize voice assistant
engine = pyttsx3.init()

# Set Tesseract installation path
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

# Create file selection window
root = tk.Tk()
root.withdraw()

print("================================")
print("       FORM XRAY")
print("================================")
print("Please select a form image.")

file_path = filedialog.askopenfilename(
    title="Choose a form image",
    filetypes=[
        ("Image files", "*.png *.jpg *.jpeg")
    ]
)

if file_path:

    print("\nReading your form...")

    # Read image and extract text
    image = Image.open(file_path)
    text = pytesseract.image_to_string(image)

    print("\n===== EXTRACTED TEXT =====")
    print(text)

    # Fields to detect
    field_names = ["Name", "Age", "City", "Email"]

    empty_fields = []
    filled_fields = []

    # Check each field
    for field in field_names:

        found = False

        for line in text.splitlines():

            if re.search(r"\b" + field + r"\b", line, re.IGNORECASE):

                found = True

                # Get text appearing after the field name
                value = re.sub(
                    r".*?\b" + field + r"\b",
                    "",
                    line,
                    count=1,
                    flags=re.IGNORECASE
                )

                value = re.sub(r"^[\s:._\-|]+", "", value)
                value = value.strip()

                # Check whether a value is present
                if value and not re.fullmatch(r"[\s._\-|]*", value):
                    filled_fields.append(field)
                else:
                    empty_fields.append(field)

                break

        if not found:
            empty_fields.append(field)

    # Display results
    print("\n===== EMPTY FIELDS =====")

    for field in empty_fields:
        print("Needs information:", field)

    print("\n===== FILLED FIELDS =====")

    for field in filled_fields:
        print("Information present:", field)

    print("\n===== FORM XRAY RESULTS =====")

    if empty_fields:
        message = (
            "Please fill these fields: "
            + ", ".join(empty_fields)
        )
    else:
        message = "All fields are filled. Great job!"

    print("Voice message:", message)

    # Speak the results
    engine.say(message)
    engine.runAndWait()

    print("\nFORM XRAY SCAN COMPLETE!")

else:
    print("No image selected.")
    engine.say("No image selected.")
    engine.runAndWait()
