class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        c1 = {}
        c2 = {}
        l = 0

        for char in s1:

            if char in c1:
                c1[char] += 1
            else:
                c1[char] = 1

        for r in range(len(s2)):

            if s2[r] in c2:
                c2[s2[r]] += 1

            else:
                c2[s2[r]] = 1

            if r - l + 1 > len(s1):

                c2[s2[l]] -= 1

                if c2[s2[l]] == 0:
                    del c2[s2[l]]
                
                l += 1

            if c1 == c2:
                return True

        return False


        