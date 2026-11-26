from pathlib import Path

FILE_PATH = Path(__file__).with_name("data.txt")


class Solution:

    def read_file_in(self) -> list[str]:
        return self.parse(FILE_PATH.read_text(encoding="UTF-8"))

    def parse(self, raw: str) -> list[str]:
        """ Turns the raw puzzle input into structured data """
        lines = raw.strip().splitlines()
        return lines

    def find_solution(self, structured_data):
        ...


def main():
    solution = Solution()
    structured_data = solution.read_file_in()
    print(f"{solution.find_solution(structured_data)=}")


if __name__ == "__main__":
    main()
