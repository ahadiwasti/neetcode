class Solution:
    def topKFrequent(self, nums, k)-> list[int]:
        if not nums or k == 0:
            return []

        freq = Counter(nums)

        heap = []
        for key, count in freq.items():
            heapq.heappush(heap, (count, key))
            if len(heap) > k:
                heapq.heappop(heap)

        res = []

        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res