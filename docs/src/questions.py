from data_manager import load_questions

OPTION_LETTERS = ["A", "B", "C", "D"]


def get_categories():
    """Ambil daftar kategori unik dari data soal."""
    categories = []
    for question in load_questions():
        if question["category"] not in categories:
            categories.append(question["category"])
    return categories


def show_categories():
    """Tampilkan kategori yang ada, lalu kembalikan sebagai list."""
    categories = get_categories()
    print("\nKategori Kuis:")
    for number, category in enumerate(categories, start=1):
        print(f"{number}. {category}")
    return categories


def find_category(categories, choice):
    """Cari kategori dari nomor atau nama. Kembalikan None jika tidak ada."""
    if choice.isdigit() and 1 <= int(choice) <= len(categories):
        return categories[int(choice) - 1]
    for category in categories:
        if category.lower() == choice.lower():
            return category
    return None


def get_questions_by_category(category):
    return [question for question in load_questions() if question["category"] == category]
