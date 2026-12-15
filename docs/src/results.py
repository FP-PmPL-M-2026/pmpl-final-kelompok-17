from datetime import datetime
from data_manager import load_results, save_results
from questions import show_categories, find_category


def save_result(quiz_result):
    """Simpan hasil kuis ke results.json. Kembalikan True jika berhasil."""
    all_results = load_results()
    quiz_result["id_result"] = max([result["id_result"] for result in all_results], default=0) + 1
    quiz_result["date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    all_results.append(quiz_result)

    try:
        save_results(all_results)
        return True
    except OSError:
        print("Gagal Menyimpan Hasil Kuis")
        return False


def show_quiz_history():
    all_results = load_results()
    if not all_results:
        print("Riwayat Kuis Tidak Ditemukan")
        return

    print("\n=== RIWAYAT KUIS ===")
    for result in all_results:
        print(f"{result['date']} | {result['user_name']} | {result['category']} | "
              f"Benar {result['correct_answers']} | Salah {result['wrong_answers']} | "
              f"Nilai {result['score']}")


def print_ranking(results, title):
    """Urutkan hasil dari nilai tertinggi, lalu tampilkan."""
    if not results:
        print("Belum Ada Data Peringkat")
        return

    ranking = sorted(results, key=lambda result: result["score"], reverse=True)
    print(f"\n=== {title} ===")
    for position, result in enumerate(ranking, start=1):
        print(f"{position}. {result['user_name']} | {result['category']} | Nilai {result['score']}")


def show_category_ranking(all_results):
    """Minta kategori sampai valid, lalu tampilkan peringkat kategori itu."""
    while True:
        categories = show_categories()
        choice = input("Pilih kategori (nomor/nama): ").strip()
        category = find_category(categories, choice)
        if category is not None:
            break
        print("Kategori Tidak Ditemukan")

    category_results = [result for result in all_results if result["category"] == category]
    print_ranking(category_results, f"PAPAN PERINGKAT - {category.upper()}")


def show_leaderboard():
    all_results = load_results()
    if not all_results:
        print("Belum Ada Data Peringkat")
        return

    while True:
        print("\n=== PAPAN PERINGKAT ===")
        print("1. Semua Kategori")
        print("2. Per Kategori")
        choice = input("Pilih: ").strip()

        if choice == "1":
            print_ranking(all_results, "PAPAN PERINGKAT - SEMUA KATEGORI")
            return
        elif choice == "2":
            show_category_ranking(all_results)
            return
        else:
            print("Pilihan tidak valid.")
