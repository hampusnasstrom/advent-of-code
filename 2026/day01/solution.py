from collections import Counter


def main():
    with open("input.txt", "r") as f:
        most_common = Counter(f.readlines()).most_common()
    print(
        "3 most common multiplied: ",
        int(most_common[0][0]) * int(most_common[1][0]) * int(most_common[2][0])
    )
    print(
        "3 least common multiplied: ",
        int(most_common[-1][0]) * int(most_common[-2][0]) * int(most_common[-3][0])
    )

if __name__ == "__main__":
    main()