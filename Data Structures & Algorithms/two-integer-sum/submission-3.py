class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        looking = dict()
        for i, v in enumerate(nums):
            if v in looking.keys():
                return [looking[v],i]
            
            else:
                looking[target-v] = i
