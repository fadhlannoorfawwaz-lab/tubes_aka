
from flask import Flask, render_template, request
import pandas as pd
import time

app = Flask(__name__)


# =====================================
# 1. MEMBACA DATASET
# =====================================

df = pd.read_csv("tourism_with_id.csv")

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

    # Mengambil rating dari dataset yang sudah diurutkan
    # menggunakan Merge Sort manual
    original_ratings = [
        float(row["Rating"])
        for row in sorted_data
    ]

    if not original_ratings:
        return []

    benchmark_results = []

    for size in input_sizes:

        if size <= len(original_ratings):

            # Sampling dari dataset asli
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

            # Duplikasi/bootstrap dari dataset asli
            copies = (
                size + len(original_ratings) - 1
            ) // len(original_ratings)

            test_data = [
                rating
                for rating in original_ratings
                for _ in range(copies)
            ][:size]

        # Target pencarian
        target = test_data[len(test_data) // 2]

        # Benchmark Binary Search Iteratif
        iterative_time = measure_benchmark(
            benchmark_iterative,
            test_data,
            target
        )

        # Benchmark Binary Search Rekursif
        recursive_time = measure_benchmark(
            benchmark_recursive,
            test_data,
            target
        )

        benchmark_results.append({
            "size": size,
            "iterative": iterative_time,
            "recursive": recursive_time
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

            start_time = time.perf_counter()

            if method == "iterative":
                results = binary_search_iterative(
                    sorted_data, target
                )

            elif method == "recursive":
                results = binary_search_recursive_all(
                    sorted_data, target
                )

            else:
                error = "Metode pencarian tidak valid."

            end_time = time.perf_counter()

            execution_time = (end_time - start_time) * 1000

            if not results and not error:
                error = "Destinasi dengan rating tersebut tidak ditemukan."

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

    sizes = [
        item["size"] for item in benchmark_results
    ]

    iterative_times = [
        item["iterative"] for item in benchmark_results
    ]

    recursive_times = [
        item["recursive"] for item in benchmark_results
    ]

    return render_template(
        "benchmark.html",
        benchmark_results=benchmark_results,
        sizes=sizes,
        iterative_times=iterative_times,
        recursive_times=recursive_times
    )


# =====================================
# 10. MENJALANKAN FLASK
# =====================================

if __name__ == "__main__":
    app.run(debug=True)
