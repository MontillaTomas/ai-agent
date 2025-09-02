import unittest
from functions.get_files_info import get_files_info


class TestGetFilesInfo(unittest.TestCase):
    def test_get_files_info_calculator_and_curr_dir(self):
        res = get_files_info("calculator", ".")
        print("Result for current directory:")
        print(res)

    def test_get_files_info_calculator_and_pkg(self):
        res = get_files_info("calculator", "pkg")
        print("Result for 'pkg' directory:")
        print(res)

    def test_get_files_info_calulator_and_bin(self):
        res = get_files_info("calculator", "/bin")
        print("Result for 'bin' directory:")
        print("\t" + res)

    def test_get_files_info_calculator_and_outside_dir(self):
        res = get_files_info("calculator", "../")
        print("Result for '../' directory:")
        print("\t" + res)


if __name__ == "__main__":
    unittest.main()
