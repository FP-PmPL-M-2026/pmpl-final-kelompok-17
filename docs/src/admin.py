from data_manager import load_questions, save_questions, ask_yes_no
from questions import OPTION_LETTERS, get_categories, show_categories, find_category, get_questions_by_category


def show_questions(category):
    print(f"\nSoal kategori {category}:")
    for question in get_questions_by_category(category):
        print(f"[ID {question['id']}] {question['question']}")


def ask_question_data():
    """Minta data soal dari Admin sampai datanya lengkap dan valid."""
    while True:
        question_text = input("Pertanyaan: ").strip()
        options = {}
        for letter in OPTION_LETTERS:
            options[letter] = input(f"Pilihan {letter}: ").strip()
        correct_answer = input("Jawaban benar (A/B/C/D): ").strip().upper()

        if question_text == "" or correct_answer == "" or "" in options.values():
            print("Data Tidak Boleh Kosong")
        elif correct_answer not in OPTION_LETTERS:
            print("Data Soal Tidak Valid")
        else:
            return {"question": question_text, "options": options, "correct_answer": correct_answer}


def ask_question_id(category):
    """Minta ID soal sampai ditemukan. Kembalikan None jika Admin mengetik 0."""
    while True:
        show_questions(category)
        question_id = input("Masukkan ID soal (0 = batal): ").strip()
        if question_id == "0":
            return None
        for question in get_questions_by_category(category):
            if str(question["id"]) == question_id:
                return question["id"]
        print("Soal Tidak Ditemukan")


def add_question(category):
    all_questions = load_questions()
    new_id = max([question["id"] for question in all_questions], default=0) + 1

    new_question = ask_question_data()
    new_question["id"] = new_id
    new_question["category"] = category

    all_questions.append(new_question)
    save_questions(all_questions)
    print("Soal berhasil ditambahkan.")


def edit_question(category):
    question_id = ask_question_id(category)
    if question_id is None:
        return

    new_data = ask_question_data()
    all_questions = load_questions()
    for question in all_questions:
        if question["id"] == question_id:
            question.update(new_data)
    save_questions(all_questions)
    print("Soal berhasil diubah.")


def delete_question(category):
    question_id = ask_question_id(category)
    if question_id is None:
        return

    all_questions = load_questions()
    remaining_questions = [question for question in all_questions if question["id"] != question_id]
    save_questions(remaining_questions)
    print("Soal berhasil dihapus.")


def manage_category(category):
    """Menu tambah / ubah / hapus untuk satu kategori."""
    while True:
        show_questions(category)
        print("\n1. Tambah soal\n2. Ubah soal\n3. Hapus soal\n4. Kembali")
        choice = input("Pilih tindakan: ").strip()

        if choice == "1":
            add_question(category)
        elif choice == "2":
            edit_question(category)
        elif choice == "3":
            delete_question(category)
        elif choice == "4":
            return
        else:
            print("Pilihan tidak valid.")


def manage_questions():
    """Menu pengelolaan soal untuk Admin."""
    while True:
        print("\n=== PENGELOLAAN SOAL ===")
        categories = show_categories()
        choice = input("Pilih kategori (nomor/nama, 0 = kembali): ").strip()

        if choice == "0":
            return
        category = find_category(categories, choice)
        if category is None:
            print("Kategori Tidak Ditemukan")
        else:
            manage_category(category)


def add_category():
    """Tambah kategori baru. Kategori baru langsung diisi soal pertama."""
    new_category = input("Nama kategori baru: ").strip()
    if new_category == "":
        print("Data Tidak Boleh Kosong")
        return

    existing_names = [category.lower() for category in get_categories()]
    if new_category.lower() in existing_names:
        print("Kategori Sudah Ada")
        return

    print("Kategori baru perlu minimal 1 soal. Isi soal pertama:")
    add_question(new_category)


def delete_category():
    """Hapus kategori beserta semua soal di dalamnya."""
    while True:
        categories = show_categories()
        choice = input("Pilih kategori yang dihapus (nomor/nama, 0 = batal): ").strip()
        if choice == "0":
            return

        category = find_category(categories, choice)
        if category is not None:
            break
        print("Kategori Tidak Ditemukan")

    if not ask_yes_no(f"Semua soal di kategori {category} ikut terhapus. Lanjutkan? (y/n): "):
        print("Penghapusan dibatalkan.")
        return

    remaining_questions = [question for question in load_questions() if question["category"] != category]
    save_questions(remaining_questions)
    print("Kategori berhasil dihapus.")


def admin_menu():
    while True:
        print("\n=== MENU ADMIN ===")
        print("1. Pengelolaan Soal")
        print("2. Tambah Kategori")
        print("3. Hapus Kategori")
        print("4. Logout")
        choice = input("Pilih menu: ").strip()

        if choice == "1":
            manage_questions()
        elif choice == "2":
            add_category()
        elif choice == "3":
            delete_category()
        elif choice == "4":
            if ask_yes_no("Yakin ingin logout? (y/n): "):
                return
        else:
            print("Pilihan tidak valid.")
