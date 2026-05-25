from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # define hash as sum of letters so we map 
        # word -> bucket where all similar anagrams are held
        my_map = {}
        for i, word in enumerate(strs): #(i, x) = (index, value)
            key = ''.join(sorted(word))
            if key in my_map:
                my_map[key].append(word)
            else:
                my_map[key] = [word]
        anagrams = list(my_map.values())
        return anagrams
        
    
            
        


        