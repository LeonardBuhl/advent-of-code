from pathlib import Path

FILE_PATH = Path(__file__).with_name("data.txt")


class Solution:

    def read_file_in(self) -> list[tuple[list[int], list[int]] | str]:
        return self.parse(FILE_PATH.read_text(encoding="UTF-8"))

    def parse(self, raw: str) -> list[tuple[list[int], list[int]] | str]:
        """ Turns the raw puzzle input into structured data """
        scratchcards = []
        lines = raw.strip().splitlines()
        for line in lines:
            # remove 'Cards XY:'
            line = line.split(":")[1]
            wins, nums = line.split("|")
            scratchcards.append((
                [int(n) for n in wins.split(" ") if n],
                [int(n) for n in nums.split(" ") if n]
            ))
        return scratchcards

    def find_solution(self, structured_data):
        result = 0
        for wins, nums in structured_data:
            matches = len(list(set(wins) & set(nums)))
            points = 2 ** (matches - 1) if matches else 0
            result += points

        return result


def main():
    solution = Solution()
    structured_data = solution.read_file_in()
    print(f"{solution.find_solution(structured_data)=}")


if __name__ == "__main__":
    main()
