class Solution:
    def topKFrequent(self, nums: list[int]) -> int:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, value in freq.items():
            buckets[value].append(num)

        product = 1
        count = 0
        for i in range(0, len(buckets)-1):
            for num in buckets[i]:
                count += 1
                product *= num
                if count == 3:
                    return product

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        nums = [int(line.strip()) for line in file.readlines()]
    solution = Solution()
    print(solution.topKFrequent(nums))
        