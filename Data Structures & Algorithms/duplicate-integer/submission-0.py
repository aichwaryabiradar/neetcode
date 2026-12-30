class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        res= Counter(i for i in nums)

        for key, value in res.items():
            if value>1:
                return True
        return False
        