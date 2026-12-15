<img width="2000" height="1414" alt="Sistem Kuis (2)" src="https://github.com/user-attachments/assets/636d34c7-b229-4717-8223-ae3046806ac0" />

# Use Cases: Sistem Manajemen Kuis

Dokumen ini menjelaskan interaksi antara pengguna dan sistem dalam menjalankan fitur-fitur pada **Sistem Manajemen Kuis**.

---

## UC1: Memulai Kuis

| Keterangan | Detail |
|---|---|
| **Aktor** | Pengguna |
| **Kebutuhan** | FR4, FR5 |

**Langkah Utama:**

1. Pengguna memilih menu **"Mulai Kuis"**.
2. Sistem meminta pengguna memasukkan nama.
3. Pengguna memasukkan nama.
4. Sistem memvalidasi nama pengguna.
5. Sistem menampilkan kategori kuis yang tersedia.
6. Pengguna memilih kategori kuis.
7. Sistem memvalidasi kategori yang dipilih.
8. Sistem memuat soal berdasarkan kategori yang dipilih.
9. Sistem memulai kuis.

**Kesalahan Input:**

| Kondisi | Respons Sistem |
|---|---|
| Nama kosong | Sistem menampilkan `"Nama Tidak Boleh Kosong"` dan meminta pengguna memasukkan ulang nama. |
| Kategori tidak valid | Sistem menampilkan `"Kategori Tidak Ditemukan"` dan meminta pengguna memilih kembali kategori. |

---

## UC2: Menjawab Pertanyaan Kuis

| Keterangan | Detail |
|---|---|
| **Aktor** | Pengguna |
| **Kebutuhan** | FR6, FR7 |

**Prasyarat:** Pengguna telah memulai kuis dan soal pertama telah ditampilkan.

**Langkah Utama:**

1. Sistem menampilkan pertanyaan kuis.
2. Sistem menampilkan empat pilihan jawaban (A, B, C, D).
3. Pengguna memilih jawaban.
4. Sistem memvalidasi jawaban.
5. Sistem memeriksa apakah jawaban benar atau salah.
6. Sistem mencatat jawaban pengguna.
7. Sistem melanjutkan ke pertanyaan berikutnya.
8. Sistem mengulangi proses hingga semua pertanyaan selesai dijawab.

**Kesalahan Input:**

| Kondisi | Respons Sistem |
|---|---|
| Jawaban tidak valid | Sistem menampilkan `"Hanya Menerima Jawaban A, B, C, atau D"` dan meminta pengguna memasukkan ulang jawaban. |
| Jawaban kosong | Sistem menampilkan `"Jawaban Tidak Boleh Kosong"` dan meminta pengguna memasukkan jawaban. |

---

## UC3: Melihat Hasil Kuis

| Keterangan | Detail |
|---|---|
| **Aktor** | Pengguna |
| **Kebutuhan** | FR8, FR9, FR10 |

**Prasyarat:** Pengguna telah menyelesaikan seluruh pertanyaan kuis.

**Langkah Utama:**

1. Sistem menghitung nilai akhir berdasarkan jawaban pengguna.
2. Sistem menghitung jumlah jawaban benar dan salah.
3. Sistem menyimpan hasil kuis ke penyimpanan lokal.
4. Sistem menampilkan hasil kuis kepada pengguna.

**Kondisi Alternatif:**

| Kondisi | Respons Sistem |
|---|---|
| Penyimpanan hasil gagal | Sistem menampilkan `"Gagal Menyimpan Hasil Kuis"`. |

---

## UC4: Melihat Riwayat Kuis

| Keterangan | Detail |
|---|---|
| **Aktor** | Pengguna |
| **Kebutuhan** | FR11 |

**Langkah Utama:**

1. Pengguna memilih menu **"Riwayat Kuis"**.
2. Sistem memuat hasil kuis yang telah disimpan.
3. Sistem menampilkan riwayat kuis pengguna.

**Kondisi Alternatif:**

| Kondisi | Respons Sistem |
|---|---|
| Riwayat belum tersedia | Sistem menampilkan `"Riwayat Kuis Tidak Ditemukan"`. |

---

## UC5: Melihat Papan Peringkat

| Keterangan | Detail |
|---|---|
| **Aktor** | Pengguna |
| **Kebutuhan** | FR12 |

**Langkah Utama:**

1. Pengguna memilih menu **"Papan Peringkat"**.
2. Sistem memuat seluruh hasil kuis yang tersimpan.
3. Sistem mengurutkan hasil berdasarkan nilai tertinggi.
4. Sistem menampilkan papan peringkat.

**Kondisi Alternatif:**

| Kondisi | Respons Sistem |
|---|---|
| Belum ada hasil kuis | Sistem menampilkan `"Belum Ada Data Peringkat"`. |

---

## UC6: Mengelola Soal Kuis

| Keterangan | Detail |
|---|---|
| **Aktor** | Admin |
| **Kebutuhan** | FR1, FR2, FR3 |

**Prasyarat:** Admin telah berhasil login dan memiliki akses ke menu pengelolaan soal.

**Langkah Utama:**

1. Admin memilih menu **"Pengelolaan Soal"**.
2. Sistem menampilkan kategori kuis yang tersedia.
3. Admin memilih kategori.
4. Sistem menampilkan soal dalam kategori yang dipilih.
5. Admin memilih tindakan tambah, ubah, atau hapus soal.
6. Admin memasukkan data soal yang diperlukan.
7. Sistem memvalidasi data yang dimasukkan.
8. Sistem menyimpan perubahan pada data soal.
9. Sistem menampilkan informasi bahwa perubahan berhasil disimpan.

**Kesalahan Input:**

| Kondisi | Respons Sistem |
|---|---|
| Data kosong | Sistem menampilkan `"Data Tidak Boleh Kosong"` dan meminta Admin melengkapi data. |
| Data soal tidak valid | Sistem menampilkan `"Data Soal Tidak Valid"` dan meminta Admin memperbaiki data. |
| ID soal tidak ditemukan | Sistem menampilkan `"Soal Tidak Ditemukan"` dan meminta Admin memasukkan ID kembali. |

---

## UC7: Keluar dari Aplikasi

| Keterangan | Detail |
|---|---|
| **Aktor** | Pengguna |
| **Kebutuhan** | FR13, FR14 |

**Langkah Utama:**

1. Pengguna memilih menu **"Keluar"**.
2. Sistem menampilkan konfirmasi keluar.
3. Pengguna mengonfirmasi pilihan keluar.
4. Sistem menutup aplikasi.

---

## UC8: Login Admin

| Keterangan | Detail |
|---|---|
| **Aktor** | Admin |
| **Kebutuhan** | FR15, FR16 |

**Prasyarat:** Admin memiliki username dan password yang telah ditentukan oleh pembuat aplikasi.

**Langkah Utama:**

1. Admin memilih menu **"Login Admin"**.
2. Sistem meminta Admin memasukkan username dan password.
3. Admin memasukkan username dan password.
4. Sistem memvalidasi kredensial Admin.
5. Sistem memeriksa kesesuaian username dan password.
6. Jika kredensial benar, sistem memberikan akses kepada Admin.
7. Sistem menampilkan menu pengelolaan Admin.

**Kondisi Alternatif:**

| Kondisi | Respons Sistem |
|---|---|
| Username atau password salah | Sistem menampilkan `"Username atau Password Salah"` dan meminta Admin mencoba login kembali. |
| Username atau password kosong | Sistem menampilkan `"Username dan Password Tidak Boleh Kosong"` dan meminta Admin melengkapi data. |
