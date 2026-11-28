class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        counter1 = Counter(s1)
        counter2 = defaultdict(int)
        
        if len(s1) > len(s2):
            return False

        for i in range(len(s1)):
            counter2 [ s2[i] ] += 1
        
        if len(s1) == 1:
            return counter1 [s1[0]] == counter2 [s1[0]]
        
        if len(s2) == len(s1):
            return counter1 == counter2
        
        if counter1 == counter2:
            return True
            
        for l in range(1, len(s2) - len(s1) + 1):
            counter2 [ s2 [l-1] ] -= 1
            if counter2 [s2 [l-1] ] == 0:
                del counter2 [s2 [l-1] ]

            if l - 1 + len(s1) - 1 < l:
                if counter2 [ s2 [l - 1 + len(s1) -1 ]] > 0: 
                    counter2 [ s2 [l - 1 + len(s1) -1 ]] -= 1
                    if counter2 [ s2 [l - 1 + len(s1) -1 ]] == 0:
                        del counter2 [ s2 [l - 1 + len(s1) -1 ]]

                counter2 [ s2 [l] ] += 1

            counter2 [ s2 [l + len (s1) -1]] += 1

            if counter2 == counter1:
                return True

        return False