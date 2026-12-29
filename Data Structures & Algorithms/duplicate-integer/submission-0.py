class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        listOfNums = nums.copy()
        for num in nums:
            listOfNums.remove(num)
            if num in listOfNums:
                return True
        return False