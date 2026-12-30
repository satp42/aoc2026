class Solution:
    def main(self, rows: list[str]) -> int:
        total = 0
        trees = []
        quick = set()
        for row in range(len(rows)):
            for col in range(len(rows[row])):
                if rows[row][col] != '#':
                    pass
                else:
                    quick.add((row, col))
                    trees.append((row, col))
        for treeA in trees:
            for treeB in trees[trees.index(treeA) + 1:]:
                if treeB[0] - treeA[0] >= 0 and treeB[1] - treeA[1] > 0:
                    dr = treeB[0] - treeA[0]
                    dc = treeB[1] - treeA[1]
                    treeC = (treeA[0] + dr + dc, treeA[1] + dc - dr)
                    treeD = (treeA[0] + dc, treeA[1] - dr)
                    if treeC in quick and treeD in quick:
                        total += 1
                else:
                    pass
        return total

if __name__ == "__main__":
    solution = Solution()
    with open('input.txt', 'r') as file:
        rows = file.read().splitlines()
    print(solution.main([list(row) for row in rows]))