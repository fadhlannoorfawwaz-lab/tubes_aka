# Analisis Perbandingan Algoritma Binary Search Iterative dan Recursive

## Identitas Kelompok

Nama Kelompok: HIHU

- Fadhlan Noor Fawwaz – 103022500108
- Rahadi Mahardika Wiranggana – 103022530014
- Achmad Fasha Hidayat – 103022500002

## Deskripsi Project

Project ini dibuat untuk membandingkan performa algoritma Binary Search Iterative dan Binary Search Recursive dalam mencari destinasi wisata berdasarkan rating.

Data destinasi wisata diurutkan terlebih dahulu menggunakan algoritma Merge Sort. Setelah itu, kedua algoritma Binary Search digunakan untuk mencari destinasi berdasarkan rating yang dimasukkan pengguna.

## Dataset

Dataset yang digunakan adalah **Indonesia Tourism Destination Dataset** dari Kaggle.

Link dataset: https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination

Kolom yang digunakan:
- Place_Name: Nama tempat wisata.
- City: Kota tempat wisata.
- Rating: Nilai rating tempat wisata.

## Algoritma yang Digunakan

1. **Merge Sort**  
   Mengurutkan data destinasi wisata berdasarkan rating secara ascending.

2. **Binary Search Iterative**  
   Mencari rating menggunakan perulangan (while) dengan membagi area pencarian menjadi dua bagian.

3. **Binary Search Recursive**  
   Mencari rating dengan memanggil fungsi secara berulang hingga data ditemukan atau area pencarian habis.

Kedua algoritma mencari posisi pertama dari rating yang sesuai, kemudian mengambil seluruh destinasi yang memiliki rating tersebut.

## Fitur Aplikasi

- Menampilkan daftar destinasi wisata.
- Mencari destinasi berdasarkan rating.
- Menampilkan hasil pencarian menggunakan Binary Search Iterative dan Recursive.
- Membandingkan waktu eksekusi kedua algoritma.
- Menampilkan grafik hasil benchmark.

## Cara Menjalankan Program

1. Pastikan Python sudah terinstal.
2. Install library yang dibutuhkan:

  - pip install flask pandas
  

3. Jalankan program:

  - python script.py

4. Buka browser dan akses:

  - http://127.0.0.1:5000

## Hasil Implementasi

**Halaman utama**

![Halaman utama](https://github.com/user-attachments/assets/7c2bc03b-34f1-46b8-ae49-7e747b94856a)

**Hasil pencarian destinasi wisata**

![Hasil pencarian](https://github.com/user-attachments/assets/95494a7c-34bf-492f-972b-0f05cbc12d15)

**Grafik perbandingan algoritma**

![Grafik perbandingan](https://github.com/user-attachments/assets/a4bb7d8b-be23-4e48-a8e2-77f8992ae0f6)

## Analisis Kompleksitas Algoritma

Analisis dilakukan pada Binary Search Iterative dan Binary Search Recursive. Kedua algoritma memiliki cara kerja berbeda, tetapi sama-sama membagi area pencarian menjadi dua pada setiap tahap.

Perlu diketahui bahwa program mencari posisi pertama dari rating yang sesuai. Jadi, ketika rating ditemukan, pencarian tidak langsung berhenti, tetapi dilanjutkan ke bagian kiri untuk memastikan tidak ada rating yang sama sebelumnya.

### 1. Binary Search Iterative

**Best Case**

Ketika rating ditemukan pada pemeriksaan pertama, algoritma tetap melanjutkan pencarian ke bagian kiri untuk memastikan posisi pertama rating tersebut.

Kompleksitas: **O(log n)**

**Average Case**

Pada kondisi rata-rata, algoritma membagi area pencarian menjadi dua secara berulang hingga posisi pertama rating ditemukan.

Kompleksitas: **O(log n)**

**Worst Case**

Pada kondisi terburuk, algoritma terus membagi area pencarian hingga area pencarian habis, misalnya ketika rating tidak ditemukan.

Kompleksitas: **O(log n)**

**Kondisi Berhenti**

Algoritma Iterative menggunakan perulangan berikut:


while left <= right:


Ketika left > right , area pencarian sudah habis sehingga perulangan berhenti. Jika rating tidak ditemukan, hasilnya adalah -1.

### 2. Binary Search Recursive

**Best Case**

Ketika rating ditemukan pada pemeriksaan pertama, fungsi tetap memanggil dirinya sendiri ke bagian kiri untuk memastikan posisi pertama rating tersebut.

Kompleksitas: **O(log n)**

**Average Case**

Pada kondisi rata-rata, fungsi membagi area pencarian menjadi dua melalui pemanggilan rekursif hingga posisi pertama rating ditemukan.

Kompleksitas: **O(log n)**

**Worst Case**

Pada kondisi terburuk, pemanggilan fungsi terus dilakukan hingga area pencarian habis, misalnya ketika rating tidak ditemukan.

Kompleksitas: **O(log n)**

**Base Case**

Base case merupakan kondisi untuk menghentikan pemanggilan fungsi secara berulang. Pada program ini, kondisinya adalah:

if left > right:
    return -1

Artinya, jika batas kiri sudah melewati batas kanan, data tidak ditemukan dan fungsi mengembalikan -1.

### 3. Perhitungan dan Alasan Kompleksitas

Kedua algoritma memiliki kompleksitas waktu O(log n) karena setiap tahap mengurangi jumlah data yang diperiksa menjadi setengah dari jumlah sebelumnya.

Urutan ukuran area pencarian:

- Tahap 1: n
- Tahap 2: n/2
- Tahap 3: n/4
- Tahap 4: n/8
- Tahap berikutnya terus dibagi dua.

Untuk menghitung jumlah tahapan, digunakan rumus:

t ≈ log₂ n

Contoh jika jumlah data adalah 1.000:

t ≈ log₂ 1000

t ≈ 9,97

Dibulatkan menjadi sekitar 10 tahapan.

**Mengapa kompleksitasnya O(log n)?**

Karena jumlah data yang diperiksa tidak bertambah satu per satu, melainkan berkurang setengah pada setiap tahap. Oleh karena itu, meskipun jumlah data semakin besar, pertambahan jumlah tahap pencarian relatif kecil.

Hal ini berlaku pada kedua algoritma, baik menggunakan perulangan maupun pemanggilan fungsi secara rekursif.

### 4. Perbandingan Kedua Algoritma

| Aspek | Iterative | Recursive |
|---|---|---|
| Cara kerja | Menggunakan perulangan | Memanggil fungsi berulang |
| Best Case | O(log n) | O(log n) |
| Average Case | O(log n) | O(log n) |
| Worst Case | O(log n) | O(log n) |
| Kondisi berhenti | left > right | Base case left > right |
| Kompleksitas ruang | O(1) | O(log n) |

Kedua algoritma memiliki kompleksitas waktu yang sama, yaitu O(log n). Perbedaannya terletak pada penggunaan memori. Binary Search Iterative menggunakan ruang konstan karena hanya memakai beberapa variabel, sedangkan Binary Search Recursive membutuhkan ruang tambahan untuk menyimpan pemanggilan fungsi.

**Catatan:** Analisis di atas membahas pencarian posisi pertama rating. Pada fitur aplikasi, pengambilan seluruh destinasi dengan rating yang sama membutuhkan tambahan waktu O(k), sehingga total kompleksitasnya menjadi O(log n + k), dengan k sebagai jumlah hasil yang ditemukan.

## Pengujian dan Benchmark

Pengujian dilakukan menggunakan beberapa ukuran data:

- 100 data
- 1.000 data
- 5.000 data
- 10.000 data
- 50.000 data
- 100.000 data

Setiap pengujian dilakukan sebanyak 3.000 kali untuk mendapatkan rata-rata waktu eksekusi.

Pengujian dibagi menjadi dua kondisi:

- **Successful Search:** Mencari rating yang tersedia di dalam data.
- **Unsuccessful Search:** Mencari rating yang tidak tersedia di dalam data.

Hasil pengujian digunakan untuk membandingkan waktu eksekusi Binary Search Iterative dan Recursive.

<img width="1228" height="897" alt="Screenshot 2026-12-31 100936" src="https://github.com/user-attachments/assets/8e22b546-883d-4e9b-a5a2-d6eb5e6df431" />

## Kesimpulan

Berdasarkan analisis, Binary Search Iterative dan Recursive memiliki kompleksitas waktu yang sama, yaitu O(log n). Keduanya mampu mempersempit area pencarian secara efisien dengan membagi data menjadi dua bagian pada setiap tahap.

Perbedaan utama terdapat pada penggunaan memori. Binary Search Iterative lebih hemat memori karena menggunakan perulangan, sedangkan Binary Search Recursive membutuhkan ruang tambahan untuk pemanggilan fungsi.

## Struktur Folder

project/
│
├── script.py
├── tourism_with_id.csv
├── templates/
│   ├── index.html
│   └── benchmark.html
│
└── static/
    ├── Style.css
    └── images/
        └── background.jpg
        
## Referensi

- Dataset: https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination
- Python: https://www.python.org/
- Flask: https://flask.palletsprojects.com/
- Pandas: https://pandas.pydata.org/
