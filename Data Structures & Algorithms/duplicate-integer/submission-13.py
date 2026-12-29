class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        items = set()
        for num in nums:
            if num in items:
                return True
            items.add(num)
        return False