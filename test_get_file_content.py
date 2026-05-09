from functions.get_file_content import get_file_content


def test_get_file_content():
    res = get_file_content("calculator", "main.py")
    print("Result for main.py:")
    print(res)

    res = get_file_content("calculator", "pkg/calculator.py")
    print("Result for pkg/calculator.py:")
    print(res)

    res = get_file_content("calculator", "/bin/cat")
    print("Result for /bin/cat:")
    print(res)

    res = get_file_content("calculator", "pkg/does_not_exist.py")
    print("Result for pkg/does_not_exist.py:")
    print(res)


if __name__ == "__main__":
    test_get_file_content()
