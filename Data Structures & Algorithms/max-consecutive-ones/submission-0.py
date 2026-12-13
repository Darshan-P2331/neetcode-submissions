class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxCnt = 0
        currCnt = 0
        for i in nums:
            if i != 1:
                maxCnt = max(maxCnt, currCnt)
                currCnt = 0
                continue
            currCnt += 1
        return max(maxCnt, currCnt)