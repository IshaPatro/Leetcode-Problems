from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        counts = Counter(nums)
        
        min_heap = []
        
        for num, freq in counts.items():
            if len(min_heap) < k:
                heapq.heappush(min_heap, (freq, num))
            elif freq > min_heap[0][0]:
                heapq.heappushpop(min_heap, (freq, num))
                
        result = [item[1] for item in min_heap]
        
        return result