class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        hashMap = {}
        for i in nums:
            hashMap[i] = hashMap.get(i, 0) + 1

        res = []
        for k, v in hashMap.items():
            if v > len(nums) // 3:
                res.append(k)
        return res