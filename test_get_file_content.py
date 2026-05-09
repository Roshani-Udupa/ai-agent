from functions.get_files_info import get_files_info


def test_get_files_info_current_directory():
    result = get_files_info("calculator", ".")

    assert "main.py" in result
    assert "tests.py" in result
    assert "pkg" in result


def test_get_files_info_pkg_directory():
    result = get_files_info("calculator", "pkg")

    assert "calculator.py" in result
    assert "render.py" in result


def test_get_files_info_bin_directory():
    result = get_files_info("calculator", "/bin")

    assert "outside the permitted working directory" in result


def test_get_files_info_parent_directory():
    result = get_files_info("calculator", "../")

    assert "outside the permitted working directory" in result
