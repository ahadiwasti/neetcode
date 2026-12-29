class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l,r = max(weights), sum(weights)

        res = r

        while l <= r:
            capacity = (l+r)//2
            day  = 1
            currload = 0
            for w in weights:
                currload+= w
                if currload > capacity:
                    day+=1
                    currload = w
            if day <= days:
                res = capacity
                r = capacity - 1
            else:
                l = capacity + 1

        return res

