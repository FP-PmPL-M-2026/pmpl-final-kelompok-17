from getpass import getpass
from data_manager import load_admin, ask_yes_no


def login_admin():
    """Kembalikan True jika login berhasil, False jika Admin menyerah."""
    admin_account = load_admin()

    while True:
        print("\n=== LOGIN ADMIN ===")
        username = input("Username: ").strip()
        password = getpass("Password: ").strip()

        if username == "" or password == "":
            print("Username dan Password Tidak Boleh Kosong")
        elif username == admin_account.get("username") and password == admin_account.get("password"):
            return True
        else:
            print("Username atau Password Salah")

        if not ask_yes_no("Coba lagi? (y/n): "):
            return False
