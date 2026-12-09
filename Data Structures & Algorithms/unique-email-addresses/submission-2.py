class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        def isValidEmail(s):
            idx=-1

            for i in range(len(s)):
                if s[i]=="@":
                    if idx!=-1:
                        return False
                    idx=i
            if idx<=0 or len(s)-idx<=5:
                return False
            return s[len(s)-4:len(s)]==".com"
        
        def validpos(s):
            idx=-1
            for i in range(len(s)):
                if s[i]=="@":
                    idx=i
                    break
            return idx
        def normaliseEmail(s):
            res=[]
            for ch in s:
                if ch=="+":
                    break
                elif ch==".":
                    continue
                else:
                    res.append(ch)
            return "".join(res)

        uniq=set()
        for email in emails:
            if isValidEmail(email):
                pos=validpos(email)
                header=normaliseEmail(email[:pos])
                end_part=email[pos:]
                final_mail=header+end_part
                uniq.add(final_mail)
                
        return len(uniq)
                    
