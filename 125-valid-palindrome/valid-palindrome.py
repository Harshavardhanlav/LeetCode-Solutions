class Solution(object):
    def isPalindrome(self, s):
        i = 0
        j = len(s)-1
        while i < j:
            print(s[i]," ",s[j])
            if s[i].isalnum() and s[j].isalnum():
                print("both")
                if s[i].lower() != s[j].lower():
                    return False
                else:
                    i+=1
                    j-=1
            elif not s[i].isalnum():
                i+=1
            else:
                j-=1
        return True

            
        