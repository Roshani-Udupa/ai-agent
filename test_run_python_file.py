from functions.run_python_file import run_python_file


def test_run_python_file_main():
    result = run_python_file("calculator", "main.py")

    assert isinstance(result, str)
    assert "Usage" in result or "usage" in result


def test_run_python_file_with_arguments():
    result = run_python_file("calculator", "main.py", ["3 + 5"])

    assert isinstance(result, str)
    assert len(result) > 0


def test_run_python_file_tests():
    result = run_python_file("calculator", "tests.py")

    assert isinstance(result, str)
    assert "passed" in result.lower() or "ok" in result.lower()


def test_run_python_file_outside_directory():
    result = run_python_file("calculator", "../main.py")

    assert "outside the permitted working directory" in result


def test_run_python_file_nonexistent():
    result = run_python_file("calculator", "nonexistent.py")

    assert "File not found" in result or "does not exist" in result


def test_run_python_file_non_python_file():
    result = run_python_file("calculator", "lorem.txt")

    assert (
        "not a Python file" in result
        or "must be a Python file" in result
        or "File not found" in result
        or "does not exist" in result
    )
