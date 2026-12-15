import json
import os

BASE_FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUESTIONS_FILE = os.path.join(BASE_FOLDER, "data", "questions.json")
RESULTS_FILE = os.path.join(BASE_FOLDER, "data", "results.json")
ADMIN_FILE = os.path.join(BASE_FOLDER, "data", "admin.json")


def read_json(file_path, default=None):
    """Baca file JSON. Jika file belum ada atau rusak, kembalikan nilai default (list kosong)."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return [] if default is None else default


def write_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def load_questions():
    return read_json(QUESTIONS_FILE)


def save_questions(questions):
    write_json(QUESTIONS_FILE, questions)


def load_results():
    return read_json(RESULTS_FILE)


def save_results(results):
    write_json(RESULTS_FILE, results)


def load_admin():
    """Baca username dan password Admin dari admin.json."""
    return read_json(ADMIN_FILE, default={})


def ask_yes_no(question):
    """Tanya y/n. Kembalikan True untuk y dan False untuk n. Input lain diulang."""
    while True:
        answer = input(question).strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Pilihan tidak valid.")
