class TimeMap:
    def __init__(self):
        self.mp = defaultdict(list)

    def set(self, key, value, timestamp):
        self.mp[key].append([value,timestamp])

    def get(self, key, target):
        entries = self.mp.get(key, [])
        res = ""
        l,r = 0, len(entries)-1
        while l <= r:
            mid = (l+r)//2
            if entries[mid][1] <= target:
                res = entries[mid][0]
                l = mid +1
            else:
                r = mid - 1

        return res
        
