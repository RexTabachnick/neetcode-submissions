class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        new = set(nums)
        starts = set()
        for num in new:
            if num-1 not in new:
                starts.add(num)
        
        longest = 0
        for start in starts:
            count = 0
            while start + count in new:
                count += 1
            if count > longest:
                longest = count
        
        return longest
