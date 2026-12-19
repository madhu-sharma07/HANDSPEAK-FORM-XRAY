
# HANDSPEAK × FORM XRAY

### An Accessibility-Focused Smart Assistant

## About the Project

HANDSPEAK × FORM XRAY is a Python-based accessibility application designed to make everyday digital tasks easier through assistive technology.

The application brings together hand gesture control, voice assistance, document scanning, smart document checklists, and general wellness awareness in one dashboard.

Our goal is to create a simple, accessible, and user-friendly digital experience.

## Features

### 1. Hand Gesture Control
- Controls the computer mouse using hand movements.
- Uses a webcam to detect hand gestures.
- Provides an alternative way to interact with the computer.

### 2. Voice & Form X-Ray
- Checks form information.
- Identifies missing fields.
- Provides spoken feedback.

### 3. Document Scanner
- Uploads document images.
- Extracts text using OCR.
- Displays the extracted information.

### 4. Smart Checklist
- Provides a document checklist.
- Allows users to mark available documents.
- Displays missing and available items.

### 5. Health Awareness Assistant
- Asks simple questions about general wellness.
- Collects user responses.
- Displays a wellness summary.
- Provides general information, not medical diagnosis.

## Accessibility Features

- Adjustable text size.
- High contrast mode.
- Voice guidance.
- Simple graphical interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| CustomTkinter | Graphical user interface |
| OpenCV | Camera and image processing |
| MediaPipe | Hand tracking |
| PyAutoGUI | Mouse control |
| Pytesseract | Optical Character Recognition |
| Pillow | Image handling |
| Pyttsx3 | Text-to-speech |

## Project Structure

HANDSPEAK_FORM_XRAY/
│
├── app.py
├── hand_mouse.py
├── form_xray.py
├── document_scanner.py
├── smart_checklist.py
├── health_assistant.py
├── README.md
└── .venv/

## Installation

1. Install Python.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.
4. Install the required packages.

Example:

```bash
pip install customtkinter opencv-python mediapipe pyautogui pytesseract Pillow pyttsx3
```

5. Install Tesseract OCR separately and configure its path.

## How to Run

Run the main dashboard using:

```powershell
.\.venv\Scripts\python.exe app.py
```

Choose any feature from the dashboard.

## Project Objective

The main objective is to explore how assistive technology can make computer interaction and everyday digital tasks more accessible.

## Important Note

The Health Awareness Assistant provides general wellness information only. It does not diagnose medical or mental health conditions.

## Future Improvements

- More hand gesture options.
- Improved keyboard accessibility.
- Additional language support.
- Better OCR accuracy.
- More accessible interface controls.

## Conclusion

HANDSPEAK × FORM XRAY demonstrates how multiple Python technologies can be combined into one accessibility-focused application.

The project aims to encourage inclusive and user-friendly technology.
