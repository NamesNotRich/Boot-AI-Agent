from functions.get_files_info import get_files_info


def test():
    result = get_files_info("calculator", ".")
    print("Result for current dirctory:")
    print(result)
    print("")

    result = get_files_info("calculator", "pkg")
    print("Result for 'pkg' dirctory:")
    print(result)
    print("")

    result = get_files_info("calculator", "/bin")
    print("Result for '/bin' dirctory:")
    print(result)
    print("")

    result = get_files_info("calculator", "../")
    print("Result for '../' dirctory")
    print(result)


if __name__ == "__main__":
    test()
