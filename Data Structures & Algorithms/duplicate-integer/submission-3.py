class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        non_duplicates = list(set(nums))
        if len(nums) == len(non_duplicates):
            return False
        return True
        # for i in nums:
        #     if i not in non_duplicates:
        #         non_duplicates.append(i)
        #     else:
        #         return True
        # return False
        