from questions import OPTION_LETTERS, show_categories, find_category, get_questions_by_category
from results import save_result


def get_user_name():
    while True:
        user_name = input("Masukkan nama: ").strip()
        if user_name != "":
            return user_name
        print("Nama Tidak Boleh Kosong")


def validate_answer(answer):
    """Kembalikan pesan error jika jawaban salah format, atau None jika valid."""
    if answer == "":
        return "Jawaban Tidak Boleh Kosong"
    if answer not in OPTION_LETTERS:
        return "Hanya Menerima Jawaban A, B, C, atau D"
    return None


def run_quiz(questions):
    """Tampilkan semua soal, lalu kembalikan daftar jawaban pengguna."""
    user_answers = []

    for number, question in enumerate(questions, start=1):
        print(f"\nSoal {number}/{len(questions)}: {question['question']}")
        for letter in OPTION_LETTERS:
            print(f"{letter}. {question['options'][letter]}")

        while True:
            answer = input("Jawaban: ").strip().upper()
            error_message = validate_answer(answer)
            if error_message is None:
                break
            print(error_message)

        user_answers.append({
            "question_id": question["id"],
            "user_answer": answer,
            "is_correct": answer == question["correct_answer"],
        })
    return user_answers


def calculate_score(user_answers):
    """Hitung jumlah benar, salah, dan nilai akhir (0-100)."""
    correct_count = sum(1 for answer in user_answers if answer["is_correct"])
    wrong_count = len(user_answers) - correct_count
    score = round(correct_count / len(user_answers) * 100)
    return correct_count, wrong_count, score


def display_result(quiz_result):
    print("\n=== HASIL KUIS ===")
    print(f"Nama          : {quiz_result['user_name']}")
    print(f"Kategori      : {quiz_result['category']}")
    print(f"Jawaban benar : {quiz_result['correct_answers']}")
    print(f"Jawaban salah : {quiz_result['wrong_answers']}")
    print(f"Nilai akhir   : {quiz_result['score']}")


def show_after_quiz_menu(quiz_result):
    """Menu setelah kuis selesai: lihat hasil atau kembali ke menu utama."""
    print("\nKuis selesai! Jawabanmu sudah tersimpan.")
    while True:
        print("1. Lihat Hasil Kuis")
        print("2. Kembali ke Menu")
        choice = input("Pilih: ").strip()

        if choice == "1":
            display_result(quiz_result)
            input("\nTekan Enter untuk kembali ke menu...")
            return
        elif choice == "2":
            return
        else:
            print("Pilihan tidak valid.")


def start_quiz():
    print("\n=== MULAI KUIS ===")
    user_name = get_user_name()

    category = None
    while category is None:
        categories = show_categories()
        if not categories:
            print("Belum ada soal. Hubungi Admin.")
            return

        choice = input("Pilih kategori (nomor/nama): ").strip()
        category = find_category(categories, choice)
        if category is None:
            print("Kategori Tidak Ditemukan")

    questions = get_questions_by_category(category)
    user_answers = run_quiz(questions)
    correct_count, wrong_count, score = calculate_score(user_answers)

    quiz_result = {
        "user_name": user_name,
        "category": category,
        "total_questions": len(questions),
        "correct_answers": correct_count,
        "wrong_answers": wrong_count,
        "score": score,
    }
    save_result(quiz_result)
    show_after_quiz_menu(quiz_result)
