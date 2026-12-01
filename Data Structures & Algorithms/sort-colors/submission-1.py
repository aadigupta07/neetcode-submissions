class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        count_0 = 0
        count_1 = 0
        count_2 = 0

        for num in nums:
            if num == 0:
                count_0+=1
            elif num == 1:
                count_1+=1
            else:
                count_2+=1


        index = 0
        while index < len(nums):
            if count_0 > 0:
                nums[index] = 0
                count_0 -= 1
            elif count_1 > 0:
                nums[index] = 1
                count_1 -= 1
            elif count_2 > 0:
                nums[index] = 2
                count_2 -= 1



            index+=1
    






            

        