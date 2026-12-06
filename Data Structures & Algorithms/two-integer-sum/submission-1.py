class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {}
        for i in range(len(nums)):
            difference = target - nums[i] #4
            if difference not in hm:
                hm[nums[i]] = i
            else:
                return [hm[difference],i]