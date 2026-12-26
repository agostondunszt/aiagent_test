from functions.run_python_files import run_python_file

def test() -> None:
    result = run_python_file("calculator", "main.py")
    print(f"result for main.py: {result}")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(f"result for main.py and 3+5: {result}")

    result = run_python_file("calculator", "tests.py")
    print(f"result for tests.py: {result}")

    result = run_python_file("calculator", "../main.py")
    print(f"result for ../main.py: {result}")

    result = run_python_file("calculator", "nonexistent.py")
    print(f"result for nonexistent.py: {result}")

    result = run_python_file("calculator", "lorem.txt")
    print(f"result for lorem.txt: {result}")

if __name__ == "__main__":
    test()
