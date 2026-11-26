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
        # init dict with 1 in each pos for the 1 ticket thats always there
        copies = [1] * len(structured_data)

        for i, (wins, nums) in enumerate(structured_data):
            matches = len(set(wins) & set(nums))

            j = i
            for j in range(i + 1, i + 1 + matches):
                # one copy of the winning card => add 1
                # three copies of the winning card => add 3
                copies[j] += copies[i]

        return sum(copies)


def main():
    solution = Solution()
    structured_data = solution.read_file_in()
    print(f"{solution.find_solution(structured_data)=}")


if __name__ == "__main__":
    main()
