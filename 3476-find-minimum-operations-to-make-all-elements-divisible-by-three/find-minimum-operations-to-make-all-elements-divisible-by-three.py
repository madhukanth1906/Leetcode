class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        num=[]
        for i in range(len(nums)):
            nums[i]=min(nums[i] % 3, 3 - (nums[i] % 3))
        return sum(nums)

        