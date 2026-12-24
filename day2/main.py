from collections.abc import Generator

PATTERN: str = "roygbv"


def read_file(file_path: str) -> Generator[str]:
    with open(file_path) as f:
        f.seek(0)
        for line in f.readlines():
            yield line.strip()


def main_pt1(file_path: str):
    line: str = next(read_file(file_path))
    i = 0
    distance = 0
    for j in range(len(line)):
        while i < len(PATTERN):
            i = (i + 1) % len(PATTERN)
            distance += 1
            if PATTERN[i] == line[j]:
                break
    return distance


def main_pt2(file_path: str):
    line: str = next(read_file(file_path))
    i = 0
    distance = 0
    for j in range(len(line)):
        while i < len(PATTERN):
            i = (i + 1) % len(PATTERN)
            distance += 1
            if PATTERN[i] == line[j]:
                break
    return distance


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="AOC txt file.")
    parser.add_argument("path", type=str, help="path of the file.")
    args = parser.parse_args()
    print(main_pt1(args.path))
    print(main_pt2(args.path))
