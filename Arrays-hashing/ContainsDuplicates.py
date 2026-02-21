from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        set_unique= list(set(nums))
        if len(set_unique)==len(nums):
            return False
        else:
            return True