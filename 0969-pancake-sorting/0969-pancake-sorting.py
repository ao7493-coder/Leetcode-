class Solution:
    def pancakeSort(self, arr: list[int]) -> list[int]:
        flips = []
        def flip(k):
            arr[:k] = arr[:k][::-1]
            flips.append(k)
        for s in range(len(arr),1,-1):
            i = arr.index(s)
            if i != s - 1 : 
                if i > 0 : 
                    flip(i+1) 
                flip(s)
        return flips
        