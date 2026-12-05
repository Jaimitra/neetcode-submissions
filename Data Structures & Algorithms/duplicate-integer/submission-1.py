class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        non_duplicates = []
        for i in nums:
            if i not in non_duplicates:
                non_duplicates.append(i)
            else:
                return True
        return False
        