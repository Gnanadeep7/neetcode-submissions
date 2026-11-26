class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        ps = 0

        freq = {0:1}

        for i in nums:
            ps += i
            required = ps - k 

            if required in freq:
                count += freq[required]
            freq[ps] = freq.get(ps,0) + 1
        return count