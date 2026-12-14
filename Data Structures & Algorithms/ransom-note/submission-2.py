class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        ransom_dict,magazine_dict={},{}
        for ch in ransomNote:
            ransom_dict[ch]=ransom_dict.get(ch,0)+1
        for ch in magazine:
            magazine_dict[ch]=magazine_dict.get(ch,0)+1

        for key in ransom_dict:
            if key not in magazine_dict.keys():
                return False
            else:
                if ransom_dict[key]>magazine_dict[key]:
                    return False
        return True