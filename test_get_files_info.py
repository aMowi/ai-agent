from functions.get_files_info import get_files_info

def main():
    test_cases = [("calculator", "."), ("calculator", "pkg"), ("calculator", "/bin"), ("calculator", "../")]

    for case in test_cases:
        if case[1] == ".":
            print(f"Result for current directory:")
            print(get_files_info(case[0], case[1]))
        else:
            print(f"Result for {case[1]} directory:")
            print(get_files_info(case[0], case[1]))


if __name__ == "__main__":
    main()