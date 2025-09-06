s="A man, a plan, a canal: Panama"
s1=''
s.lower()
for i in range(0,len(s)):
    if s[i].isalpha():
        s1=s1+s[i]
if(s1==s1[::-1]):
        print("True")
else:
        print("False")
