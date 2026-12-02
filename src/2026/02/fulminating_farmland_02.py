from pathlib import Path

FILE_PATH = Path(__file__).with_name("data.txt")


class Solution:

    def read_file_in(self) -> str:
        return self.parse(FILE_PATH.read_text(encoding="UTF-8"))

    def parse(self, raw: str) -> str:
        """ Turns the raw puzzle input into structured data """
        return raw.strip()

    def find_solution(self, structured_data):
        pos = {c: i for i, c in enumerate("roygbv")}
        # Best order: all r's first, then the rest in descending band order.
        arranged = sorted(
            structured_data, key=lambda c: (pos[c] != 0, -pos[c]))
        # Start on r; same colour means a full lap of 6.
        prog = "r" + "".join(arranged)
        return sum((pos[b] - pos[a] - 1) % 6 + 1 for a, b in zip(prog, prog[1:]))


def main():
    solution = Solution()
    structured_data = solution.read_file_in()
    print(f"{solution.find_solution(structured_data)=}")


if __name__ == "__main__":
    main()
