s="Learning Python is very easy from Ashish Sir"
print(s.find("Python"))
print(s.find("Java"))
print(s.find("r"))
print(s.rfind("r"))

 
s="abcabcabcabcadda"
print(s.count('a'))
print(s.count('ab'))
print(s.find('a',3,10))


s="Learning Python is very difficult from Ashish Sir"
s1=s.replace("difficult","easy")
print(s1)


s="Learning Python is very difficult from Ashish Sir"
ls=s.split()
print(ls)
print(len(ls))


s="22-02-2022"
ls=s.split("-")
print(ls)


s="www.ashish.com"
ls=s.split(".")
print(ls)


l=['Nagpur','Pune','Mumbai','Delhi']
s=' '.join(l)
print(s)



s="Learning Python is very easy from Ashish Sir"
ls=s.split()
print(ls)
ls=ls[::-1]
print(ls)
s=' '.join(ls)
print(s)



s="Learning Python is very easy from Ashish Sir"
ls=s.split()
print(ls)
ans=""
for i in range(len(ls)):
    ans = ans + ls[i][::-1]+" "
print(ans)



s="ABCDABBCDABBBCCCDDEEEF"
ans=""
for i in s:
    if i not in ans:
        ans=ans+i
        print(ans)