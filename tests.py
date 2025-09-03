import unittest
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


class TestGetFilesInfo(unittest.TestCase):
    def test_get_files_info_calculator_and_curr_dir(self):
        res = get_files_info("calculator", ".")
        print("\nResult for current directory:")
        print(res)

    def test_get_files_info_calculator_and_pkg(self):
        res = get_files_info("calculator", "pkg")
        print("\nResult for 'pkg' directory:")
        print(res)

    def test_get_files_info_calulator_and_bin(self):
        res = get_files_info("calculator", "/bin")
        print("\nResult for 'bin' directory:")
        print("\t" + res)

    def test_get_files_info_calculator_and_outside_dir(self):
        res = get_files_info("calculator", "../")
        print("\nResult for '../' directory:")
        print("\t" + res)


class TestGetFileContent(unittest.TestCase):
    def test_get_file_content_calculator_and_main(self):
        res = get_file_content("calculator", "main.py")
        print("\nResult for 'main.py' file:")
        print(res)

    def test_get_file_content_calculator_and_pkg_calculator(self):
        res = get_file_content("calculator", "pkg/calculator.py")
        print("\nResult for 'pkg/calculator.py' file:")
        print(res)

    def test_get_file_content_calculator_and_bin_cat(self):
        res = get_file_content("calculator", "/bin/cat")
        print("\nResult for '/bin/cat' file:")
        print("\t" + res)

    def test_get_file_content_calculator_and_pkg_does_not_exist(self):
        res = get_file_content("calculator", "pkg/does_not_exist.py")
        print("\nResult for 'pkg/does_not_exist.py' file:")
        print("\t" + res)


class TestWriteFile(unittest.TestCase):
    def test_write_file_within_directory(self):
        res = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        print("\nResult for writing to 'lorem.txt' file:")
        print(res)

    def test_write_file_creates_directories(self):
        res = write_file(
            "calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"
        )
        print("\nResult for writing to 'pkg/morelorem.txt' file:")
        print(res)

    def test_write_file_outside_directory(self):
        res = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        print("\nResult for writing to '/tmp/temp.txt' file:")
        print(res)


class TestRunPythonFile(unittest.TestCase):
    def test_run_python_file_success(self):
        res = run_python_file("calculator", "main.py")
        print("\nResult for running 'main.py' file:")
        print(res)

    def test_run_python_file_with_args(self):
        res = run_python_file("calculator", "main.py", ["3 + 5"])
        print("\nResult for running 'main.py' file with args:")
        print(res)

    def test_run_python_file_syntax_error(self):
        res = run_python_file("calculator", "tests.py")
        print("\nResult for running 'tests.py' file:")
        print(res)

    def test_run_python_file_outside_directory(self):
        res = run_python_file("calculator", "../main.py")
        print("\nResult for running '../main.py' file:")
        print(res)

    def test_run_python_file_nonexistent(self):
        res = run_python_file("calculator", "nonexistent.py")
        print("\nResult for running 'nonexistent.py' file:")
        print(res)


if __name__ == "__main__":
    unittest.main()
