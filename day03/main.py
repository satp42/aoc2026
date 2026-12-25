class Solution:
    def main(self, rows: list[str]) -> int:
        total = 0
        for row in range(len(rows)):
            for col in range(len(rows[row])):
                if rows[row][col] != '#':
                    pass
                else:
                    for d in range(1, min(len(rows)-row, len(rows[row])-col)):
                        if (rows[row+d][col] == '#') and (rows[row][col+d] == '#') and (rows[row+d][col+d] == '#'):
                            total += 1
        return total

if __name__ == "__main__":
    solution = Solution()
    with open('example.txt', 'r') as file:
        rows = file.readlines()
    print(solution.main(rows))