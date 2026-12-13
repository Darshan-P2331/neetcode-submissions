class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        cnt, res = 1, nums[0]
        for i in nums:
            cnt += (1 if i == res else -1)
            if cnt == 0:
                cnt = 1
                res = i
        return res