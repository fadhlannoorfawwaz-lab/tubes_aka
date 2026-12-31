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
   - Memilih metode pencarian Iteratif atau Rekursif.
   - Memasukkan nilai rating yang ingin dicari.
   - Menampilkan destinasi wisata yang memiliki rating sesuai.
   - Menampilkan waktu eksekusi pencarian.
   - Membandingkan waktu eksekusi kedua algoritma melalui halaman benchmark.

6. Cara Menjalankan Aplikasi

  Pastikan Python sudah terpasang, kemudian ikuti langkah berikut:
  
  1. Unduh atau clone repository.
  2. Buka folder proyek melalui terminal.
  3. Instal Flask:
  
     - pip install flask

  4. Jalankan aplikasi:

     - python app.py
  
  5. Buka alamat berikut pada browser:
  
     - http://127.0.0.1:5000

6. Hasil Implementasi

  - Halaman Pencarian
  Menampilkan formulir untuk memasukkan rating dan memilih algoritma pencarian.
  
  <img width="1630" height="836" alt="Screenshot 2026-12-31 100319" src="https://github.com/user-attachments/assets/7c2bc03b-34f1-46b8-ae49-7e747b94856a" />

  
  - Hasil Pencarian
  Menampilkan daftar destinasi wisata yang sesuai dengan rating yang dimasukkan.
  
  <img width="1280" height="882" alt="Screenshot 2026-12-31 100520" src="https://github.com/user-attachments/assets/95494a7c-34bf-492f-972b-0f05cbc12d15" />

  
  - Grafik Perbandingan
  Menampilkan perbandingan waktu eksekusi Binary Search Iteratif dan Rekursif berdasarkan ukuran data.

  <img width="1228" height="897" alt="Screenshot 2026-12-31 100936" src="https://github.com/user-attachments/assets/a4bb7d8b-be23-4e48-a8e2-77f8992ae0f6" />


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
      <img width="1630" height="836" alt="image" src="https://github.com/user-attachments/assets/18c7044e-04b1-41cb-8973-de0edd883016" />
    - Mencari destinasi wisata berdasarkan rating dengan binary search iteratif(4.5)
      <img width="1280" height="882" alt="image" src="https://github.com/user-attachments/assets/178c1f79-d711-4ae6-a69f-7c1484931919" />
    - Mencari destinasi wisata berdasarkan rating dengan binary search rekursif(4.5)
      <img width="1211" height="887" alt="image" src="https://github.com/user-attachments/assets/921cb030-9c09-494e-9b6b-fe21b78d96f9" />
    - Tombol untuk menampilkan grafik running time
      <img width="460" height="237" alt="image" src="https://github.com/user-attachments/assets/35a593d7-d649-4fac-8ae4-d964d9e9b189" />
    - Tampilan Analisis Running Time
      <img width="1228" height="897" alt="image" src="https://github.com/user-attachments/assets/cdb56d19-c80d-498b-9cb5-311006d046ac" />
    - Jika ingin melihat salah satu dari grafik algoritma, cukup untuk mengklik dari salah satu tombol berikut hingga tombol yang di klik menjadi tercoret
      before:
      <img width="1095" height="540" alt="image" src="https://github.com/user-attachments/assets/cdb9d215-9245-4dae-bcba-57ee7e2f3714" />
      after:
      <img width="1165" height="540" alt="image" src="https://github.com/user-attachments/assets/0786dbb4-99a6-49f1-84fb-293f0c1da090" />





    


