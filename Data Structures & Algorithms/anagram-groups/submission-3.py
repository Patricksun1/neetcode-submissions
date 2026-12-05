class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        dictList = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            
            dictList[tuple(count)].append(s)
        
        for d in dictList:
            res.append(dictList[d])
        
        return res
             
            


        


            

                
            
      