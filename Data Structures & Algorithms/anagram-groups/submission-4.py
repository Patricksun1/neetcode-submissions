class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        anagramDict = defaultdict(list)

        for s in strs:
            currDict = [0] * 26
            for c in s:
                currDict[ord(c) - ord('a')] += 1

            anagramDict[tuple(currDict)].append(s)

        for l in anagramDict.values():

            res.append(l)


        return res    
        

            



        


            

                
            
      