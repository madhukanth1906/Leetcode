class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        numb = [abs(num) for num in nums]
        numb.sort(reverse=True)
        return numb[0] * numb[1] * 100000
