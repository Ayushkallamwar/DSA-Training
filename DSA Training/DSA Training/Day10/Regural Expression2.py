import re
count=0
matcher=re.finditer("ab","abababaab")
for match in matcher:
    count+=1
    print(match.start(), '...', match.end(), '...', match.group())
print("Total no of group occurrences : ", count)