from pathlib import Path

FILE_PATH = Path(__file__).with_name("data.txt")


class Solution:

    def read_file_in(self) -> list[int]:
        return self.parse(FILE_PATH.read_text(encoding="UTF-8"))

    def parse(self, raw: str) -> list[int]:
        """ Turns the raw puzzle input into structured data """
        lines = raw.strip().splitlines()
        numbers = [int(x) for x in lines]
        return numbers

    def find_solution(self, structured_data):
        n = len(structured_data)

        frequency = {}
        for i in range(n):
            frequency[structured_data[i]] = frequency.get(
                structured_data[i], 0) + 1

        sorted_frequency = sorted(
            frequency.items(), key=lambda item: item[1], reverse=True)

        return sorted_frequency[-1][0] * sorted_frequency[-2][0] * sorted_frequency[-3][0]


def main():
    solution = Solution()
    structured_data = solution.read_file_in()
    print(f"{solution.find_solution(structured_data)=}")


if __name__ == "__main__":
    main()
