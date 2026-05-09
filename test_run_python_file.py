from functions.run_python_file import run_python_file


def test_run_python_file():
    res = run_python_file("calculator", "main.py")
    print("Result for main.py:")
    print(res)

    res = run_python_file("calculator", "main.py", ["3 + 5"])
    print("Result for main.py with arguments:")
    print(res)

    res = run_python_file("calculator", "tests.py")
    print("Result for tests.py:")
    print(res)

    res = run_python_file("calculator", "../main.py")
    print("Result for ../main.py:")
    print(res)

    res = run_python_file("calculator", "nonexistent.py")
    print("Result for nonexistent.py:")
    print(res)

    res = run_python_file("calculator", "lorem.txt")
    print("Result for lorem.txt:")
    print(res)


if __name__ == "__main__":
    test_run_python_file()
