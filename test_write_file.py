from functions.write_file import write_file


def test_write_file_lorem():
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")

    assert isinstance(result, str)
    assert "Successfully wrote" in result or "written" in result.lower()


def test_write_file_pkg():
    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")

    assert isinstance(result, str)
    assert "Successfully wrote" in result or "written" in result.lower()


def test_write_file_outside_directory():
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")

    assert "outside the permitted working directory" in result
