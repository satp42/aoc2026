class Solution:
    strip = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    def __init__(self, s: str) -> None:
        self.s = s

    def distance(self, curr: int, target: int) -> int:
        strip_length = len(self.strip)
        if target > curr:
            return target - curr
        if target < curr:
            return (strip_length - curr) + target
        return strip_length

    def solutionOne(self) -> int:
        curr = 0
        total = 0
        for char in self.s:
            target = self.strip[char]
            total += self.distance(curr, target)
            curr = target
        return total
    def greedy(self) -> int:
        freq = {}
        for char in self.s:
            freq[char] = freq.get(char, 0) + 1
        curr = 0
        total = 0
        while any(freq.values()):
            chosenDistance = 0
            for char, count in freq.items():
                if count > 0:
                    target = self.strip[char]
                    if self.distance(curr, target) > chosenDistance:
                        chosenDistance = self.distance(curr, target)
                        chosenChar = char
            total += chosenDistance
            freq[chosenChar] -= 1
            curr = self.strip[chosenChar]
        return total


if __name__ == "__main__":
    with open("input.txt", "r") as file:
        lines = file.readlines()
    solution = Solution(lines[0].strip())
    print(solution.solutionOne())
    print(solution.greedy())