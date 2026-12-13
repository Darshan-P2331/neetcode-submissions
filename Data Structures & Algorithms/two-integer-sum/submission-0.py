class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapp={}
        for i, val in enumerate(nums):
            diff = target - val
            if diff in mapp:
                return [mapp.get(diff), i]
            mapp[val] = mapp.get(val, i)