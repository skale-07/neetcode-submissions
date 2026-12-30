class Solution:
    #count all elements within array using dict
    #sort dict descending with respect to counts
    #use for loop with range of k elems
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        hMap = {}
        for n in nums:
            hMap[n] = hMap.get(n, 0) + 1

        sortedhMap = sorted(hMap.items(), key=lambda x: -x[1])

        output = []
        for i in range(0, k):
            output.append(sortedhMap[i][0])
        
        return output 
        