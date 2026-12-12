class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        left=0
        right=0
        right=len(nums)-1
        while left<right:
            sum=nums[left]+nums[right]
            if (sum==target):
                return left+1,right+1
            elif (sum<target):
                left+=1
            else:
                right-=1
        return -1,-1
                
