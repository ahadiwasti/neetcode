class Solution:
    def topKFrequent(self, nums, k)-> list[int]:
        if k == 0:
            return []
        counts = Counter(nums)
        buckets = [[] for _ in range(len(nums)+1)]
        for key, count in counts.items():
            buckets[count].append(key)
        res = []
        for i in range(len(buckets)-1, 0, -1):
            for item in buckets[i]:
                res.append(item)
                if len(res) >= k:
                    return res

        return res