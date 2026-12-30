Analisis Perbandingan Binary Search Iteratif dan Rekursif

1. Identitas Kelompok
  Nama Kelompok: HIHU
  Anggota:
    - Fadhlan Noor Fawwaz – 103022500108
    - Rahadi Mahardika Wiranggana - 103022530014
    - Achmad Fasha Hidayat - 103022500002

2. Deskripsi Proyek
  Proyek ini merupakan aplikasi web sederhana untuk mencari destinasi wisata di Indonesia berdasarkan nilai rating.
  
  Aplikasi menggunakan dua metode Binary Search, yaitu Iteratif dan Rekursif. Kedua metode tersebut diterapkan untuk mencari dan membandingkan data rating destinasi wisata.

3. Dataset
  Dataset yang digunakan adalah *Indonesia Tourism Destination Dataset* dari Kaggle.
  
  Dataset utama: `tourism_with_id.csv`
  
  Kolom yang digunakan:
  - `Place_Name`: Nama destinasi wisata.
  - `City`: Kota lokasi wisata.
  - `Rating`: Nilai rating destinasi wisata.
  
  Sumber dataset:  
  https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination

4. Algoritma yang Digunakan

  A. Merge Sort
  Merge Sort digunakan untuk mengurutkan data berdasarkan nilai rating sebelum proses pencarian dilakukan.
  
  - Kompleksitas waktu: O(n log n)
  - Kompleksitas ruang: O(n)
  
  B. Binary Search Iteratif
  Binary Search Iteratif mencari data dengan membagi ruang pencarian menjadi dua bagian secara berulang menggunakan perulangan.
  
  - Kompleksitas terbaik: O(1)
  - Kompleksitas rata-rata: O(log n)
  - Kompleksitas terburuk: O(log n)
  
  C. Binary Search Rekursif
  Binary Search Rekursif menggunakan pemanggilan fungsi secara berulang untuk mempersempit ruang pencarian.
  
  - Kompleksitas terbaik: O(1)
  - Kompleksitas rata-rata: O(log n)
  - Kompleksitas terburuk: O(log n)

5. Fitur Aplikasi
  1. Memilih metode pencarian Iteratif atau Rekursif.
  2. Memasukkan nilai rating yang ingin dicari.
  3. Menampilkan destinasi wisata yang memiliki rating sesuai.
  4. Menampilkan waktu eksekusi pencarian.
  5. Membandingkan waktu eksekusi kedua algoritma melalui halaman benchmark.
  6. Cara Menjalankan Aplikasi

  Pastikan Python sudah terpasang, kemudian ikuti langkah berikut:
  
  1. Unduh atau clone repository.
  2. Buka folder proyek melalui terminal.
  3. Instal Flask:
  
     ```bash
     pip install flask
     ```
  
  4. Jalankan aplikasi:
  
     ```bash
     python app.py
     ```
  
  5. Buka alamat berikut pada browser:
  
     ```text
     http://127.0.0.1:5000
     ```

6. Hasil Implementasi

  - Halaman Pencarian
  Menampilkan formulir untuk memasukkan rating dan memilih algoritma pencarian.
  
  
  
  - Hasil Pencarian
  Menampilkan daftar destinasi wisata yang sesuai dengan rating yang dimasukkan.
  
  
  
  - Grafik Perbandingan
  Menampilkan perbandingan waktu eksekusi Binary Search Iteratif dan Rekursif berdasarkan ukuran data.



7. Pengujian dan Analisis

  Pengujian dilakukan menggunakan beberapa ukuran data, yaitu 100, 1.000, 5.000, 10.000, 50.000, dan 100.000 data.
  
  Waktu eksekusi kedua algoritma diukur untuk mengetahui perbedaan performanya. Pengujian menggunakan data yang telah diurutkan sebelum proses pencarian dimulai.
  
  Hasil pengujian digunakan untuk membandingkan waktu eksekusi Binary Search Iteratif dan Rekursif.
  
  Tabel Kompleksitas
  
  | Algoritma | Best Case | Average Case | Worst Case |
  |---|---|---|---|
  | Binary Search Iteratif | O(1) | O(log n) | O(log n) |
  | Binary Search Rekursif | O(1) | O(log n) | O(log n) |

8. Kesimpulan
  Binary Search Iteratif dan Rekursif memiliki kompleksitas waktu yang sama, yaitu O(log n) pada kondisi rata-rata dan terburuk.
  Perbedaan keduanya terletak pada cara implementasi. Metode Iteratif menggunakan perulangan, sedangkan metode Rekursif menggunakan pemanggilan fungsi secara berulang.
  
  Melalui pengujian ini, performa kedua metode dapat dibandingkan berdasarkan waktu eksekusi pada berbagai ukuran data.

9. Struktur Folder
  
  ```text
  Indonesia-Tourism/
  │
  ├── app.py
  ├── tourism_with_id.csv
  │
  ├── templates/
  │   ├── index.html
  │   └── benchmark.html
  │
  ├── static/
  │   ├── Style.css
  │   └── images/
  │       └── background.jpg
  │
  ├── screenshots/
  │
  └── README.md
  ```

10. Referensi
  - Kaggle. *Indonesia Tourism Destination Dataset*. https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination
  - Cormen, T. H., et al. *Introduction to Algorithms*. MIT Press.

11. Dokumentasi
    - Dasbor
      <img width="1908" height="922" alt="image" src="https://github.com/user-attachments/assets/f8ce161a-216c-4bc3-8f56-0fe65887018a" />
    - Mencari destinasi wisata berdasarkan rating dengan binary search iteratif(4.5)
      <img width="1901" height="916" alt="image" src="https://github.com/user-attachments/assets/e5440c54-f9d0-4943-855e-78491db223c4" />
    - Mencari destinasi wisata berdasarkan rating dengan binary search rekursif(4.5)
      <img width="1887" height="912" alt="image" src="https://github.com/user-attachments/assets/ad632c2c-83f2-47ab-a9f6-668da5759757" />
    - Tombol untuk menampilkan grafik running time
      <img width="1902" height="300" alt="image" src="https://github.com/user-attachments/assets/03b1a970-5b33-47ea-a115-fd2d5434888b" />
    - Tampilan Analisis Running Time
      <img width="1903" height="922" alt="image" src="https://github.com/user-attachments/assets/9cbf42ab-1370-4aaf-ba91-604c2ee9dd85" />
    - Jika ingin melihat salah satu dari grafik algoritma, cukup untuk mengklik dari salah satu tombol berikut hingga tombol yang di klik menjadi tercoret
      before:
      <img width="190" height="65" alt="image" src="https://github.com/user-attachments/assets/5fc07105-305d-44d6-86ac-989f48b5d223" />
      after:
      <img width="212" height="78" alt="image" src="https://github.com/user-attachments/assets/fdaaf60b-86e9-4b30-8c9e-0a57ebf71ab1" />




    


