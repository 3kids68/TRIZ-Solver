import timeit
from src.engine import TRIZEngine

def main():
    engine = TRIZEngine("data")

    test_str = "speed weight power moving object accuracy reliability"

    time_taken = timeit.timeit(
        lambda: engine.normalize_input_to_parameter(test_str),
        number=10000
    )

    print(f"Time taken for 10000 iterations: {time_taken:.4f} seconds")

if __name__ == "__main__":
    main()
