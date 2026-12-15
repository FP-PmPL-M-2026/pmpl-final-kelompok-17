# Design: Sistem Manajemen Kuis

## Code Structures

| Fungsi | Tugas | Kebutuhan |
|---|---|---|
| `main_menu()` | Menampilkan menu utama dan mengarahkan pengguna ke fitur aplikasi | FR13 |
| `start_quiz()` | Menjalankan proses memulai kuis | FR4, FR5 |
| `get_user_name()` | Meminta dan memvalidasi nama pengguna | FR4 |
| `show_categories()` | Menampilkan kategori kuis yang tersedia | FR1, FR5 |
| `get_questions_by_category()` | Mengambil daftar soal berdasarkan kategori yang dipilih | FR2, FR5 |
| `run_quiz()` | Menjalankan kuis dan menampilkan pertanyaan beserta pilihan jawaban | FR6 |
| `validate_answer()` | Memvalidasi dan memeriksa jawaban pengguna | FR7 |
| `calculate_score()` | Menghitung nilai akhir serta jumlah jawaban benar dan salah | FR8 |
| `display_result()` | Menampilkan hasil kuis kepada pengguna | FR9 |
| `save_result()` | Menyimpan hasil kuis ke dalam file JSON | FR10 |
| `show_quiz_history()` | Menampilkan riwayat kuis yang telah disimpan | FR11 |
| `show_leaderboard()` | Menampilkan daftar peringkat berdasarkan nilai tertinggi | FR12 |
| `admin_login()` | Meminta Admin memasukkan username dan password | FR15 |
| `validate_admin()` | Memvalidasi username dan password Admin | FR15 |
| `admin_dashboard()` | Menampilkan menu khusus Admin setelah berhasil login | FR16 |
| `admin_logout()` | Mengakhiri sesi Admin dan mengembalikan ke menu utama | FR16 |
| `manage_questions()` | Menampilkan menu pengelolaan soal untuk Admin yang telah login | FR3, FR16 |
| `add_question()` | Menambahkan soal baru ke dalam kumpulan soal | FR3 |
| `edit_question()` | Mengubah soal yang sudah tersedia | FR3 |
| `delete_question()` | Menghapus soal berdasarkan ID soal | FR3 |
| `load_questions()` | Memuat data soal dari `questions.json` | FR1, FR2, FR3, NFR2 |
| `save_questions()` | Menyimpan perubahan data soal ke `questions.json` | FR3, NFR2 |
| `load_results()` | Memuat data hasil kuis dari `results.json` | FR11, FR12, NFR2 |
| `load_admin()` | Memuat data akun Admin dari `admin.json` | FR15 |
| `back_to_menu()` | Mengembalikan pengguna ke menu utama | FR14 |
| `exit_application()` | Mengakhiri aplikasi | FR14 |

## Data Storage

### 1. Question Data

Semua pertanyaan dan pilihan jawaban disimpan dalam file `questions.json`.

**Example:**

```json
[
  {
    "id": 1,
    "category": "Matematika",
    "question": "7 + 7 =",
    "options": {
      "A": "14",
      "B": "16",
      "C": "8",
      "D": "13"
    },
    "correct_answer": "A"
  },
  {
    "id": 2,
    "category": "Matematika",
    "question": "7 * 9 = ",
    "options": {
      "A": "89",
      "B": "63",
      "C": "67",
      "D": "53"
    },
    "correct_answer": "B"
  }
]
```

### 2. Quiz Results Data

Semua hasil kuis pengguna disimpan dalam file `results.json`.

**Example:**

```json
[
  {
    "id_result": 1,
    "user_name": "Aska",
    "category": "Matematika",
    "total_questions": 10,
    "correct_answers": 8,
    "wrong_answers": 2,
    "score": 80,
    "date": "2026-12-14 14:30:00"
  },
  {
    "id_result": 2,
    "user_name": "Budi",
    "category": "Pengetahuan Umum",
    "total_questions": 10,
    "correct_answers": 9,
    "wrong_answers": 1,
    "score": 90,
    "date": "2026-12-14 15:00:00"
  }
]
```

### 3. Customer/User Answers

Jawaban pengguna selama kuis disimpan sementara dalam bentuk list of dictionary di dalam Python. Data ini digunakan untuk menghitung nilai akhir sebelum hasil kuis disimpan ke `results.json`.

**Example:**

```python
[
    {
        "question_id": 1,
        "user_answer": "A",
        "is_correct": True
    },
    {
        "question_id": 2,
        "user_answer": "C",
        "is_correct": False
    }
]
```

### 4. Admin Data

Data akun Admin disimpan dalam file `admin.json`. Data ini digunakan untuk memvalidasi username dan password ketika Admin melakukan login.

**Example:**

```json
[
  {
    "username": "admin",
    "password_hash": "hashed_password"
  }
]
```

Password disimpan dalam bentuk hash, bukan teks biasa. Nilai `hashed_password` di atas hanya contoh placeholder, bukan password yang dapat langsung digunakan.

## Project Structure

Struktur folder proyek menggunakan pemisahan antara kode program, data, dan dokumentasi.

```text
quiz-management-system/
│
├── src/
│   ├── main.py
│   ├── auth.py
│   ├── admin.py
│   ├── quiz.py
│   ├── questions.py
│   ├── results.py
│   └── data_manager.py
│
├── data/
│   ├── questions.json
│   ├── results.json
│   └── admin.json
│
├── docs/
│   ├── 01_plan.md
│   ├── 02_requirements.md
│   ├── 03_use_case.md
│   └── 04_design.md
│
└── README.md
```

## Technology

| Komponen | Teknologi |
|---|---|
| Bahasa Pemrograman | Python |
| Antarmuka | Command Line Interface (CLI) |
| Penyimpanan Data | JSON |
| Pengelolaan Data | Python `json` module |
| Pengelolaan Tanggal | Python `datetime` module |
| Autentikasi Admin | Python `hashlib` module |

## Non-Functional Design

| Kebutuhan | Implementasi |
|---|---|
| NFR1 – Performance | Menggunakan fungsi Python yang sederhana dan pemrosesan data lokal. |
| NFR2 – Reliability | Menyimpan data soal, hasil kuis, dan akun Admin ke file JSON agar tetap tersedia setelah aplikasi ditutup. |
| NFR3 – Usability | Menyediakan menu CLI dan instruksi yang mudah dipahami. |
| NFR4 – Maintainability | Memisahkan program menjadi beberapa modul dan fungsi berdasarkan tanggung jawabnya. |
| NFR5 – Portability | Menggunakan Python dan modul bawaan agar dapat dijalankan di Windows, Linux, dan macOS. |
