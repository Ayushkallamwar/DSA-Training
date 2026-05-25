import re
count=0
pattern=re.compile("ab")
matcher=pattern.finditer("abababaab")
#print(matcher)
for match in matcher:
    count+=1
    print(match.start(), '...', match.end(), '...', match.group())
print("Total no of group occurrences : ", count)