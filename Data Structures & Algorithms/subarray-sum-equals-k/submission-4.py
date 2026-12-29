class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sm = defaultdict(int)
        sm[0] = 1
        count = 0
        res = 0
        for n in range(len(nums)):
            count += nums[n]
            if count - k in sm:
                res += sm[count - k]
            sm[count] += 1
        return res