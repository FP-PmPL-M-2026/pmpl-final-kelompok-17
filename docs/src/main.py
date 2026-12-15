import sys
from auth import login_admin
from data_manager import ask_yes_no
from admin import admin_menu
from quiz import start_quiz
from results import show_quiz_history, show_leaderboard


def back_to_menu():
    input("\nTekan Enter untuk kembali ke menu...")


def exit_application():
    if ask_yes_no("Yakin ingin keluar? (y/n): "):
        print("Terima kasih!")
        sys.exit()


def main_menu():
    while True:
        print("\n=== SISTEM MANAJEMEN KUIS ===")
        print("1. Mulai Kuis")
        print("2. Riwayat Kuis")
        print("3. Papan Peringkat")
        print("4. Login Admin")
        print("5. Keluar")
        choice = input("Pilih menu: ").strip()

        if choice == "1":
            start_quiz()
        elif choice == "2":
            show_quiz_history()
            back_to_menu()
        elif choice == "3":
            show_leaderboard()
            back_to_menu()
        elif choice == "4":
            if login_admin():
                admin_menu()
        elif choice == "5":
            exit_application()
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main_menu()
