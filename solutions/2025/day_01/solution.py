# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2025/day/1

from ...base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2025
    _day = 1
    Max_number = 99
    Min_number = 0

    def show_input(self):
        print(f"\n{self.input} (type: {type(self.input)})\n")

    # @answer(1234)
    def part_1(self) -> int:
        self.use_test_data = True
        start = 50
        count = 0
        big_turns = 0
        for i in range(len(self.input)):
            rounds = 0
            if "L" in self.input[i]:
                number = int(self.input[i].strip("L"))
                if number > 100:
                    rounds= int(number/100)
                    number = number - (100*rounds)
                if (start-number) >= 0:
                    start -=number
                else:
                    start = 100 -(number - start)
            elif "R" in self.input[i]:
                number = int(self.input[i].strip("R"))
                if number > 100:
                    rounds= int(number/100)
                    number = number - (100*rounds)
                if (start+number) <= 99:
                    start += number
                else:
                    start=(start+number)-100
            if start ==0:
                count +=1
            if rounds >1:
                # print(f"In inut {self.input[i]} i added {rounds} counts")
                big_turns +=rounds
        print(f"I found {count} zeros we are in {start} and there were {big_turns} rounds")

    # @answer(1234)
    def part_2(self) -> int:
        pass
