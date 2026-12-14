class Solution:
    def numRescueBoats(self, people, limit)-> int:
        boat = 0
        l,r = 0,len(people)-1
        people.sort()

        while l <= r:
            diff = limit - people[r]
            boat +=1
            r-=1

            if diff >= people[l]:
                l+=1

        return boat