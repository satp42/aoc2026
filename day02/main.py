class Solution:
    def lineReader(self, s: str) -> int:
        strip = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
        curr = 0
        total = 0
        for char in s:
            target = strip[char]
            if target > curr:
                total += target - curr
                curr = target
            elif target < curr:
                total += (6-curr) + target
                curr = target
            else:
                total += 6
        return total

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        lines = file.readlines()
    solution = Solution()
    print(solution.lineReader(lines[0].strip()))