
import customtkinter as ctk
import subprocess
import os
import sys
import pyttsx3

# ==========================================
# HANDSPEAK x FORM XRAY
# Main Dashboard
# ==========================================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

BG = "#FFF5F7"
SIDEBAR = "#A85782"
DARK = "#422C3B"
MUTED = "#8E7885"
WHITE = "#FFFFFF"
GREEN = "#648F78"
LIGHT_PINK = "#FCE7F3"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = ctk.CTk()
app.title("HANDSPEAK x FORM XRAY")
app.geometry("1100x750")
app.minsize(850, 650)
app.configure(fg_color=BG)

# ==========================================
# VARIABLES
# ==========================================

current_text_size = "Medium"
high_contrast_enabled = False
voice_guidance_enabled = False

SIZE_VALUES = {
    "Small": 12,
    "Medium": 15,
    "Large": 19
}

text_widgets = []
feature_cards = []
settings_window = None

try:
    voice_engine = pyttsx3.init()
except Exception as error:
    voice_engine = None
    print("Voice engine error:", error)


# ==========================================
# TEXT SIZE
# ==========================================

def add_text_widget(widget, base_size, weight="normal",
                    normal_color=DARK):

    text_widgets.append(
        (widget, base_size, weight, normal_color)
    )


def apply_text_size(choice):

    global current_text_size

    current_text_size = choice
    selected_size = SIZE_VALUES[choice]

    for widget, base_size, weight, normal_color in text_widgets:

        try:
            new_size = int(base_size * selected_size / 15)

            widget.configure(
                font=("Arial", new_size, weight)
            )

        except Exception:
            pass


# ==========================================
# VOICE GUIDANCE
# ==========================================

def speak_guidance(message):

    if voice_guidance_enabled and voice_engine:

        try:
            voice_engine.say(message)
            voice_engine.runAndWait()

        except Exception as error:
            print("Voice error:", error)


def toggle_voice_guidance():

    global voice_guidance_enabled

    voice_guidance_enabled = not voice_guidance_enabled

    if voice_guidance_enabled:

        speak_guidance("Voice guidance is now enabled.")

    elif voice_engine:

        try:
            voice_engine.stop()

        except Exception:
            pass


# ==========================================
# HIGH CONTRAST
# ==========================================

def toggle_high_contrast():

    global high_contrast_enabled

    high_contrast_enabled = not high_contrast_enabled

    if high_contrast_enabled:

        app.configure(fg_color="#FFFFFF")
        main.configure(fg_color="#FFFFFF")
        sidebar.configure(fg_color="#222222")

        for widget, base_size, weight, normal_color in text_widgets:

            try:
                if widget.master == sidebar:
                    widget.configure(text_color="#FFFFFF")
                else:
                    widget.configure(text_color="#111111")

            except Exception:
                pass

        for card in feature_cards:

            card.configure(
                fg_color="#FFFFFF",
                border_color="#111111"
            )

        status.configure(
            text="HIGH CONTRAST MODE: ON",
            text_color="#006400"
        )

    else:

        app.configure(fg_color=BG)
        main.configure(fg_color=BG)
        sidebar.configure(fg_color=SIDEBAR)

        for widget, base_size, weight, normal_color in text_widgets:

            try:
                widget.configure(text_color=normal_color)

            except Exception:
                pass

        for card in feature_cards:

            card.configure(
                fg_color=WHITE,
                border_color="#EBD9E2"
            )

        status.configure(
            text="SYSTEM READY | 5 TOOLS AVAILABLE",
            text_color=GREEN
        )


# ==========================================
# LAUNCH FEATURES
# ==========================================

def launch(filename):

    file_path = os.path.join(BASE_DIR, filename)

    if os.path.isfile(file_path):

        speak_guidance(
            "Opening " + filename.replace("_", " ")
        )

        try:

            subprocess.Popen(
                [sys.executable, file_path],
                cwd=BASE_DIR
            )

        except Exception as error:

            status.configure(
                text="Could not open feature.",
                text_color="#B00020"
            )

            print("Launch error:", error)

    else:

        status.configure(
            text="File not found: " + filename,
            text_color="#B00020"
        )


# ==========================================
# ACCESSIBILITY SETTINGS
# ==========================================

def open_accessibility_settings():

    global settings_window

    if settings_window is not None:

        try:

            if settings_window.winfo_exists():
                settings_window.lift()
                return

        except Exception:
            pass

    settings_window = ctk.CTkToplevel(app)

    settings_window.title("Accessibility Settings")
    settings_window.geometry("460x500")
    settings_window.resizable(False, False)
    settings_window.configure(fg_color=BG)
    settings_window.transient(app)

    def close_settings():

        global settings_window

        settings_window.destroy()
        settings_window = None

    settings_window.protocol(
        "WM_DELETE_WINDOW",
        close_settings
    )

    heading = ctk.CTkLabel(
        settings_window,
        text="ACCESSIBILITY SETTINGS",
        font=("Arial", 22, "bold"),
        text_color=DARK
    )

    heading.pack(pady=(25, 20))

    size_label = ctk.CTkLabel(
        settings_window,
        text="Dashboard Text Size",
        font=("Arial", 15),
        text_color=DARK
    )

    size_label.pack(pady=5)

    size_menu = ctk.CTkOptionMenu(
        settings_window,
        values=["Small", "Medium", "Large"],
        command=apply_text_size,
        fg_color=SIDEBAR,
        button_color="#874365",
        text_color=WHITE
    )

    size_menu.set(current_text_size)
    size_menu.pack(pady=10)

    contrast_switch = ctk.CTkSwitch(
        settings_window,
        text="High Contrast Mode",
        command=toggle_high_contrast,
        progress_color=GREEN,
        button_color=SIDEBAR,
        text_color=DARK
    )

    contrast_switch.pack(pady=15)

    if high_contrast_enabled:
        contrast_switch.select()

    voice_switch = ctk.CTkSwitch(
        settings_window,
        text="Voice Guidance",
        command=toggle_voice_guidance,
        progress_color=GREEN,
        button_color=SIDEBAR,
        text_color=DARK
    )

    voice_switch.pack(pady=15)

    if voice_guidance_enabled:
        voice_switch.select()

    note = ctk.CTkLabel(
        settings_window,
        text="Choose settings that make the app easier to use.",
        font=("Arial", 12),
        text_color=MUTED,
        wraplength=350
    )

    note.pack(pady=20)

    close_button = ctk.CTkButton(
        settings_window,
        text="Close",
        command=close_settings,
        fg_color=SIDEBAR,
        hover_color="#874365",
        width=180
    )

    close_button.pack(pady=10)


# ==========================================
# SIDEBAR
# ==========================================

sidebar = ctk.CTkFrame(
    app,
    width=235,
    corner_radius=0,
    fg_color=SIDEBAR
)

sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

logo = ctk.CTkLabel(
    sidebar,
    text="HANDSPEAK",
    font=("Arial", 25, "bold"),
    text_color=WHITE
)

logo.pack(pady=(35, 5))
add_text_widget(logo, 25, "bold", WHITE)

subtitle = ctk.CTkLabel(
    sidebar,
    text="x FORM XRAY",
    font=("Arial", 18, "bold"),
    text_color=WHITE
)

subtitle.pack(pady=5)
add_text_widget(subtitle, 18, "bold", WHITE)

tagline = ctk.CTkLabel(
    sidebar,
    text="Accessibility made easier",
    font=("Arial", 12),
    text_color=LIGHT_PINK
)

tagline.pack(pady=(5, 35))
add_text_widget(tagline, 12, "normal", LIGHT_PINK)

settings_button = ctk.CTkButton(
    sidebar,
    text="Accessibility Settings",
    command=open_accessibility_settings,
    fg_color=WHITE,
    text_color=SIDEBAR,
    hover_color=LIGHT_PINK,
    height=40
)

settings_button.pack(
    padx=15,
    pady=10,
    fill="x"
)

sidebar_footer = ctk.CTkLabel(
    sidebar,
    text="Designed for everyone",
    font=("Arial", 12),
    text_color=LIGHT_PINK
)

sidebar_footer.pack(side="bottom", pady=25)
add_text_widget(sidebar_footer, 12, "normal", LIGHT_PINK)


# ==========================================
# MAIN DASHBOARD
# ==========================================

main = ctk.CTkFrame(
    app,
    fg_color=BG,
    corner_radius=0
)

main.pack(side="right", fill="both", expand=True)

welcome = ctk.CTkLabel(
    main,
    text="Welcome to HANDSPEAK x FORM XRAY",
    font=("Arial", 25, "bold"),
    text_color=DARK
)

welcome.pack(
    anchor="w",
    padx=35,
    pady=(25, 5)
)

add_text_widget(welcome, 25, "bold", DARK)

description = ctk.CTkLabel(
    main,
    text="Your smart accessibility assistant dashboard",
    font=("Arial", 14),
    text_color=MUTED
)

description.pack(
    anchor="w",
    padx=35,
    pady=(0, 15)
)

add_text_widget(description, 14, "normal", MUTED)


# ==========================================
# FEATURE CARDS
# ==========================================

cards_area = ctk.CTkScrollableFrame(
    main,
    fg_color="transparent",
    scrollbar_button_color=SIDEBAR
)

cards_area.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=5
)

features = [

    (
        "01 | HAND GESTURE CONTROL",
        "Control your mouse using hand movements.",
        "hand_mouse.py"
    ),

    (
        "02 | VOICE & FORM XRAY",
        "Check forms and identify missing information.",
        "form_xray.py"
    ),

    (
        "03 | DOCUMENT SCANNER",
        "Scan documents and extract their text.",
        "document_scanner.py"
    ),

    (
        "04 | SMART CHECKLIST",
        "Check documents and track what is available.",
        "smart_checklist.py"
    ),

    (
        "05 | HEALTH AWARENESS ASSISTANT",
        "Understand your daily wellness through simple questions.",
        "health_assistant.py"
    )
]

for title, description_text, filename in features:

    card = ctk.CTkFrame(
        cards_area,
        fg_color=WHITE,
        corner_radius=15,
        border_width=1,
        border_color="#EBD9E2"
    )

    card.pack(
        fill="x",
        padx=10,
        pady=7,
        ipady=5
    )

    feature_cards.append(card)

    card_title = ctk.CTkLabel(
        card,
        text=title,
        font=("Arial", 16, "bold"),
        text_color=DARK
    )

    card_title.pack(
        anchor="w",
        padx=18,
        pady=(8, 3)
    )

    add_text_widget(card_title, 16, "bold", DARK)

    card_description = ctk.CTkLabel(
        card,
        text=description_text,
        font=("Arial", 12),
        text_color=MUTED
    )

    card_description.pack(
        anchor="w",
        padx=18,
        pady=3
    )

    add_text_widget(card_description, 12, "normal", MUTED)

    open_button = ctk.CTkButton(
        card,
        text="Open Feature",
        width=130,
        height=32,
        fg_color=GREEN,
        hover_color="#4D765F",
        command=lambda f=filename: launch(f)
    )

    open_button.pack(
        anchor="e",
        padx=18,
        pady=(5, 8)
    )


# ==========================================
# ABOUT PROJECT
# ==========================================

about_card = ctk.CTkFrame(
    main,
    fg_color=LIGHT_PINK,
    corner_radius=15
)

about_card.pack(
    fill="x",
    padx=35,
    pady=10
)

about_title = ctk.CTkLabel(
    about_card,
    text="ABOUT OUR PROJECT",
    font=("Arial", 16, "bold"),
    text_color=DARK
)

about_title.pack(
    anchor="w",
    padx=15,
    pady=(12, 5)
)

about_text = ctk.CTkLabel(
    about_card,
    text=(
        "HANDSPEAK x FORM XRAY is an accessibility-focused "
        "application designed to make everyday digital tasks easier.\n\n"
        "It combines hand gesture control, voice and form checking, "
        "document scanning, smart checklists and general wellness awareness.\n\n"
        "Our goal is to create a simple and inclusive digital experience."
    ),
    font=("Arial", 12),
    text_color=DARK,
    justify="left",
    wraplength=750
)

about_text.pack(
    anchor="w",
    padx=15,
    pady=(5, 12)
)


# ==========================================
# STATUS
# ==========================================

status = ctk.CTkLabel(
    main,
    text="SYSTEM READY | 5 TOOLS AVAILABLE",
    font=("Arial", 12, "bold"),
    text_color=GREEN
)

status.pack(
    anchor="w",
    padx=35,
    pady=(5, 15)
)


# ==========================================
# START APPLICATION
# ==========================================

app.mainloop()
