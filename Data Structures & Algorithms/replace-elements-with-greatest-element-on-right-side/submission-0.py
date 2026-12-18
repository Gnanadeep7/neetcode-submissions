class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        max_right = -1 
        ans = [0] * len(arr)
        
        for i in range(len(arr)-1,-1,-1):
            ans[i] = max_right
            max_right = max(arr[i],max_right)   
        return ans
