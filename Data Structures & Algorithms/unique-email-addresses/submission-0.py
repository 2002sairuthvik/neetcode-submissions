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
        
        def normaliseEmail(s):
            res=[]
            seen_at=False
            seen_plus=False

            for i in range(len(s)):
                ch=s[i]
                if ch=="@":
                    seen_at=True
                    res.append(ch)
                elif seen_at:
                    res.append(ch)
                elif ch=="+":
                    seen_plus=True
                elif not seen_plus and ch!=".":
                    res.append(ch)
            return "".join(res)

        uniq=set()
        for email in emails:
            if isValidEmail(email):
                uniq.add(normaliseEmail(email))
        return len(uniq)
                    
