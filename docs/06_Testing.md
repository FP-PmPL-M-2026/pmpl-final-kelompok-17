# System Testing

Pengujian dilakukan menggunakan metode **Black Box Testing** untuk memastikan setiap fitur aplikasi berjalan sesuai dengan kebutuhan yang telah ditentukan.

## Test Results

| No. | Feature / Module | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| 1 | Menu Utama | Menampilkan menu, memilih menu tidak valid, dan keluar aplikasi | Menu berjalan sesuai pilihan dan validasi input | Passed |
| 2 | Mulai Kuis | Memasukkan nama dan memilih kategori kuis | Nama dan kategori divalidasi dengan benar | Passed |
| 3 | Menjawab Soal | Memasukkan jawaban kosong, tidak valid, dan huruf kecil | Jawaban divalidasi dan diproses dengan benar | Passed |
| 4 | Hasil Kuis | Menguji semua jawaban benar, salah, dan kombinasi | Jumlah benar, salah, dan nilai akhir dihitung dengan benar | Passed |
| 5 | Penyimpanan Hasil | Menyimpan hasil kuis dan menguji kegagalan penyimpanan | Hasil tersimpan dan kegagalan ditangani dengan baik | Passed |
| 6 | Riwayat Kuis | Membuka riwayat saat data tersedia dan kosong | Riwayat ditampilkan sesuai kondisi data | Passed |
| 7 | Papan Peringkat | Menguji peringkat keseluruhan, per kategori, dan data kosong | Peringkat diurutkan sesuai nilai dan kategori | Passed |
| 8 | Login Admin | Menguji login benar, salah, input kosong, dan logout | Autentikasi dan pengelolaan sesi Admin berjalan sesuai ketentuan | Passed |
| 9 | Pengelolaan Soal | Menambah, mengubah, dan menghapus soal serta menguji input tidak valid | Data soal berhasil dikelola dan divalidasi | Passed |
| 10 | Pengelolaan Kategori | Menambah dan menghapus kategori serta menguji input tidak valid | Kategori dikelola sesuai ketentuan | Passed |
| 11 | Penyimpanan Data | Menguji data setelah aplikasi dibuka kembali, file hilang, dan file rusak | Aplikasi menangani penyimpanan dan kondisi file dengan baik | Passed |

## Testing Summary

| Keterangan | Hasil |
|---|---:|
| Total Test Scenarios | 11 |
| Passed | 11 |
| Failed | 0 |
| Success Rate | 100% |

**Conclusion:** Berdasarkan hasil pengujian, seluruh 47 skenario pengujian berhasil dijalankan dengan status Passed. Fitur utama aplikasi Sistem Manajemen Kuis berjalan sesuai dengan hasil yang diharapkan pada skenario pengujian.
