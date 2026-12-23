class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        n = len(people)
        total = 0
        i, j = 0, n-1
        while i <= j:
            if people[i] + people[j] > limit:
                total += 1
                j -= 1
            else:
                total += 1
                j -= 1
                i += 1
        
        return total

