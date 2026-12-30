
from flask import Flask, render_template, request
import pandas as pd
import time

app = Flask(__name__)


# =====================================
# 1. MEMBACA DATASET
# =====================================

df = pd.read_csv("../data/tourism.csv")

required_columns = ["Place_Name", "City", "Rating"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Kolom {column} tidak ditemukan dalam dataset.")

df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
df = df.dropna(subset=["Rating", "Place_Name", "City"])

data = df.to_dict(orient="records")


# =====================================
# 2. MERGE SORT                
# =====================================

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i]["Rating"] <= right[j]["Rating"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Mengurutkan data destinasi berdasarkan Rating
sorted_data = merge_sort(data)


# =====================================
# 3. BINARY SEARCH ITERATIF
# =====================================

def binary_search_iterative(arr, target):
    left = 0
    right = len(arr) - 1
    first_index = -1

    # Mencari posisi pertama rating yang cocok
    while left <= right:
        mid = (left + right) // 2
        current = arr[mid]["Rating"]

        if current == target:
            first_index = mid
            right = mid - 1
        elif current < target:
            left = mid + 1
        else:
            right = mid - 1

    if first_index == -1:
        return []

    # Mengambil semua destinasi dengan rating sama
    results = []
    index = first_index

    while index < len(arr) and arr[index]["Rating"] == target:
        results.append(arr[index])
        index += 1

    return results


# =====================================
# 4. BINARY SEARCH REKURSIF
# =====================================

def binary_search_recursive(arr, target, left=0, right=None):
    if right is None:
        right = len(arr) - 1

    if left > right:
        return -1

    mid = (left + right) // 2
    current = arr[mid]["Rating"]

    if current == target:
        first_index = binary_search_recursive(
            arr, target, left, mid - 1
        )

        if first_index == -1:
            return mid

        return first_index

    elif current < target:
        return binary_search_recursive(
            arr, target, mid + 1, right
        )

    else:
        return binary_search_recursive(
            arr, target, left, mid - 1
        )


def binary_search_recursive_all(arr, target):
    first_index = binary_search_recursive(arr, target)

    if first_index == -1:
        return []

    results = []
    index = first_index

    while index < len(arr) and arr[index]["Rating"] == target:
        results.append(arr[index])
        index += 1

    return results


# =====================================
# 5. BINARY SEARCH UNTUK BENCHMARK
# =====================================
# Bagian ini mengukur pencarian posisi data,
# bukan proses mengambil semua data duplikat.

def benchmark_iterative(arr, target):
    left = 0
    right = len(arr) - 1
    first_index = -1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            first_index = mid
            right = mid - 1
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return first_index


def benchmark_recursive(arr, target, left=0, right=None):
    if right is None:
        right = len(arr) - 1

    if left > right:
        return -1

    mid = (left + right) // 2

    if arr[mid] == target:
        earlier = benchmark_recursive(
            arr, target, left, mid - 1
        )

        return mid if earlier == -1 else earlier

    elif arr[mid] < target:
        return benchmark_recursive(
            arr, target, mid + 1, right
        )

    else:
        return benchmark_recursive(
            arr, target, left, mid - 1
        )


# =====================================
# 6. MENGUKUR RUNNING TIME
# =====================================

def measure_benchmark(search_function, arr, target, repetitions=3000):

    # Warm-up sebelum pengukuran
    search_function(arr, target)

    start = time.perf_counter_ns()

    for _ in range(repetitions):
        search_function(arr, target)

    end = time.perf_counter_ns()

    average_ns = (end - start) / repetitions

    # Nanodetik ke milidetik
    return average_ns / 1_000_000




# =====================================
# 7. MENJALANKAN BENCHMARK
# =====================================

def run_benchmark():

    input_sizes = [100, 1000, 5000, 10000, 50000, 100000]

    original_ratings = [
        float(row["Rating"])
        for row in sorted_data
    ]

    if not original_ratings:
        return []

    benchmark_results = []

    for size in input_sizes:

        if size <= len(original_ratings):

            # Sampling sistematis dari dataset asli
            if size == 1:
                test_data = [original_ratings[0]]
            else:
                test_data = [
                    original_ratings[
                        round(
                            i * (len(original_ratings) - 1)
                            / (size - 1)
                        )
                    ]
                    for i in range(size)
                ]

        else:

            # Duplikasi data asli untuk memenuhi ukuran input
            copies = (
                size + len(original_ratings) - 1
            ) // len(original_ratings)

            test_data = [
                rating
                for rating in original_ratings
                for _ in range(copies)
            ][:size]

        # Beberapa target yang tersebar dalam data
        target_positions = [
            0,
            len(test_data) // 4,
            len(test_data) // 2,
            (3 * len(test_data)) // 4,
            len(test_data) - 1
        ]

        targets = [
            test_data[position]
            for position in target_positions
        ]

        # Mengukur rata-rata waktu pencarian berhasil
        iterative_success_times = []
        recursive_success_times = []

        for target in targets:

            iterative_time = measure_benchmark(
                benchmark_iterative,
                test_data,
                target
            )

            recursive_time = measure_benchmark(
                benchmark_recursive,
                test_data,
                target
            )

            iterative_success_times.append(iterative_time)
            recursive_success_times.append(recursive_time)

        average_iterative_success = (
            sum(iterative_success_times)
            / len(iterative_success_times)
        )

        average_recursive_success = (
            sum(recursive_success_times)
            / len(recursive_success_times)
        )

        # Target yang dipastikan tidak ditemukan
        missing_target = original_ratings[0] - 1

        # Mengukur pencarian yang tidak berhasil
        iterative_unsuccessful = measure_benchmark(
            benchmark_iterative,
            test_data,
            missing_target
        )

        recursive_unsuccessful = measure_benchmark(
            benchmark_recursive,
            test_data,
            missing_target
        )

        benchmark_results.append({
            "size": size,

            "iterative_success": average_iterative_success,
            "recursive_success": average_recursive_success,

            "iterative_unsuccessful": iterative_unsuccessful,
            "recursive_unsuccessful": recursive_unsuccessful
        })

    return benchmark_results



# =====================================
# 8. ROUTE PENCARIAN DESTINASI
# =====================================


@app.route("/", methods=["GET", "POST"])
def index():

    results = []
    execution_time = 0
    target = None
    error = None
    method = "iterative"

    if request.method == "POST":

        try:
            target = float(request.form["Rating"])
            method = request.form.get("method", "iterative")

            if not 0 <= target <= 5:
                raise ValueError

            # Validasi metode pencarian
            if method not in ["iterative", "recursive"]:
                error = "Metode pencarian tidak valid."

            else:
                start_time = time.perf_counter()

                if method == "iterative":
                    results = binary_search_iterative(
                        sorted_data, target
                    )

                else:
                    results = binary_search_recursive_all(
                        sorted_data, target
                    )

                end_time = time.perf_counter()

                execution_time = (
                    end_time - start_time
                ) * 1000

                if not results:
                    error = (
                        "Destinasi dengan rating tersebut "
                        "tidak ditemukan."
                    )

        except ValueError:
            error = "Masukkan rating yang valid antara 0 sampai 5."

    return render_template(
        "index.html",
        results=results,
        execution_time=execution_time,
        target=target,
        error=error,
        method=method
    )
    


# =====================================
# 9. ROUTE HALAMAN BENCHMARK
# =====================================


@app.route("/benchmark", methods=["POST"])
def benchmark():

    benchmark_results = run_benchmark()

    return render_template(
        "benchmark.html",
        benchmark_results=benchmark_results
    )



# =====================================
# 10. MENJALANKAN FLASK
# =====================================

if __name__ == "__main__":
    app.run(debug=True)
