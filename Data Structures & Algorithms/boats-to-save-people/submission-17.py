class Solution:
    def numRescueBoats(self, people, limit)-> int:
        people.sort()
        l,r = 0, len(people)-1
        boat = 0

        while l<=r:
            diff = limit - people[r]
            boat+=1
            r-=1

            if diff >= people[l]:
                l+=1

        return boat

S:O(nlogn)
T:O(1)