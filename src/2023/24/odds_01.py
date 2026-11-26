
from pathlib import Path

FILE_PATH = Path(__file__).with_name("data.txt")


class Solution:

    def parse(self, lines: list[str]) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
        hailstones = []
        for line in lines:
            pos, vel = line.split("@")
            hailstones.append((
                tuple(int(n) for n in pos.split(",")),
                tuple(int(n) for n in vel.split(",")),
            ))
        return hailstones

    def read_file_in(self):
        return self.parse(FILE_PATH.read_text(encoding="UTF-8").strip().splitlines())

    def find_solution(self, structured_data):
        ...


def main():
    solution = Solution()
    structured_data = solution.read_file_in()
    print(f"{solution.find_solution(structured_data)=}")


if __name__ == "__main__":
    main()