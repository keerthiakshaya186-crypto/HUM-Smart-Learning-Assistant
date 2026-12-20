
from pathlib import Path
import re
import pyttsx3
from pypdf import PdfReader
from pptx import Presentation

HUM_FOLDER = Path(__file__).resolve().parent
current_text = ""
current_file = ""

def read_study_material(file_name):
    file_path = HUM_FOLDER / file_name

    if not file_path.exists():
        print("\nFile not found. Check the file name.")
        return ""

    text = ""

    try:
        if file_path.suffix.lower() == ".pdf":
            reader = PdfReader(str(file_path))
            for page in reader.pages:
                text += (page.extract_text() or "") + "\n"

        elif file_path.suffix.lower() == ".pptx":
            presentation = Presentation(str(file_path))
            for slide_number, slide in enumerate(presentation.slides, 1):
                text += f"\nTopic {slide_number}\n"
                for shape in slide.shapes:
                    if shape.has_text_frame:
                        text += shape.text + "\n"

        else:
            print("Please upload a PDF or PPTX file.")
            return ""

        return text.strip()

    except Exception as error:
        print("Unable to read the file:", error)
        return ""


def simplify_text(text):
    cleaned = re.sub(r"\s+", " ", text)
    sentences = re.split(r"(?<=[.!?])\s+", cleaned)

    notes = []
    for sentence in sentences:
        sentence = sentence.strip()
        if len(sentence.split()) >= 4:
            notes.append(sentence)

    return notes


def make_simple_notes(text):
    notes = simplify_text(text)

    print("\n========== HUM SIMPLE NOTES ==========\n")

    if not notes:
        print("No readable text was found.")
        return ""

    for number, sentence in enumerate(notes, 1):
        print(f"{number}. {sentence}")

    return "\n".join(notes)


def make_questions(text):
    keywords = [
        "artificial intelligence", "machine learning", "GIS",
        "rainfall", "warehouse", "storage", "farmers",
        "traditional knowledge", "objectives", "post-harvest"
    ]

    print("\n========== IMPORTANT QUESTIONS ==========\n")

    count = 1
    for keyword in keywords:
        if keyword.lower() in text.lower():
            print(f"{count}. Explain the role of {keyword} in this project.")
            count += 1

    print(f"\nTotal suggested questions: {count - 1}")


def make_audio(text):
    if not text.strip():
        print("No notes available for audio.")
        return

    try:
        print("\nHUM is preparing your audio explanation...")
        engine = pyttsx3.init()
        engine.setProperty("rate", 145)
        engine.setProperty("volume", 1.0)
        engine.say("Welcome to HUM. Here are your simple study notes.")
        engine.say(text)
        engine.runAndWait()
        engine.stop()
        print("\nAudio explanation completed.")

    except Exception as error:
        print("Audio error:", error)


def display_menu():
    print("\n================================")
    print("             HUM MENU")
    print("================================")
    print("1. Upload study material")
    print("2. Get simple notes")
    print("3. Get important questions")
    print("4. Get audio explanation")
    print("5. Exit")
    print("================================")


def main():
    global current_text, current_file

    print("================================")
    print("        WELCOME TO HUM")
    print("================================")

    name = input("What is your name? ")
    print(f"\nHello {name}! HUM is ready to help you study.")

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\nHUM: Select your study material.")
            file_name = input("Enter your PDF or PPTX file name: ").strip()
            new_text = read_study_material(file_name)

            if new_text:
                current_text = new_text
                current_file = file_name
                print("\nHUM successfully read your study material!")
                print("File:", current_file)

        elif choice == "2":
            if current_text:
                make_simple_notes(current_text)
            else:
                print("\nPlease upload study material first.")

        elif choice == "3":
            if current_text:
                make_questions(current_text)
            else:
                print("\nPlease upload study material first.")

        elif choice == "4":
            if current_text:
                notes = simplify_text(current_text)
                make_audio(" ".join(notes))
            else:
                print("\nPlease upload study material first.")

        elif choice == "5":
            print("\nThank you for using HUM. Happy learning!")
            break

        else:
            print("\nInvalid choice. Please enter 1 to 5.")


if __name__ == "__main__":
    main()

