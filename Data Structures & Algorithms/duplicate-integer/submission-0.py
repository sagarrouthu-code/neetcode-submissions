class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        cont = set()
        for i in nums:
            if i in cont:
                return True
            else:
                cont.add(i)
        return False