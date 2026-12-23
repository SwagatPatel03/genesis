from time import perf_counter

print("GENESIS Benchmark Engine v0.3\n")

def benchmark(func, *args, **kwargs):
    start_time = perf_counter()
    result = func(*args, **kwargs)
    end_time = perf_counter()
    elapsed_time = end_time - start_time
    return result, elapsed_time

def run_benchmark(func, *args, repetitions=10, **kwargs):
    if repetitions <= 0:
        raise ValueError("Repetitions cannot be zero or negative")
    timings = []
    for _ in range(repetitions):
        result, elapsed_time = benchmark(func, *args, **kwargs)
        timings.append(elapsed_time)
    return result, timings

def display_results(func, result, timings):
    print("\nBenchmark : ", func.__name__)

    print(f"Repetitions : {len(timings)}\n")

    for index, elapsed_time in enumerate(timings, start=1):
        if elapsed_time < 1e-3:
            print(f"Run {index:02}: {elapsed_time * 1e6:.2f} µs")
        else:
            print(f"Run {index:02}: {elapsed_time * 1e3:.2f} ms")

    print(f"\nResult: {result}")

def calculate_sum(min_val, max_val):
    total = 0
    for i in range(min_val, max_val + 1):
        total += i
    return total

def calculate_squares(min_val, max_val):
    total = 0
    for i in range(min_val, max_val + 1):
        total += i ** 2
    return total

def greet():
    return "Hello"

def square(num):
    return num ** 2

def multiply(a, b, c):
    return a * b * c

result, timings = run_benchmark(calculate_sum, 1, 1_000_000, repetitions=10)

display_results(calculate_sum, result, timings)

result, timings = run_benchmark(multiply, 10, b=20, c=30, repetitions=5)

display_results(multiply, result, timings)


# result, elapsed_time = benchmark(calculate_squares, 1, 500_000)

# print("\nBenchmark 2: Sum of squares")
# print(f"Result :  {result}")
# print(f"Execution time : {elapsed_time:.2f} ms")

# result, elapsed_time = benchmark(calculate_sum, min_val=1, max_val=100)

# print("\nBenchmark 3")
# print(f"Result :  {result}")
# print(f"Execution time : {elapsed_time:.2f} ms")

# result, elapsed_time = benchmark(greet)

# print("\nBenchmark 4")
# print(f"Result :  {result}")
# print(f"Execution time : {elapsed_time:.2f} ms")

# result, elapsed_time = benchmark(square, 25)

# print("\nBenchmark 5")
# print(f"Result :  {result}")
# print(f"Execution time : {elapsed_time:.2f} ms")

# result, elapsed_time = benchmark(multiply, 10, 20, 30)

# print("\nBenchmark 6")
# print(f"Result :  {result}")
# print(f"Execution time : {elapsed_time:.2f} ms")

# result, elapsed_time = benchmark(multiply, 10, b=20, c=30)

# print("\nBenchmark 7")
# print(f"Result :  {result}")
# print(f"Execution time : {elapsed_time:.2f} ms")