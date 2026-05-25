#     j=1 j=2 j=3 j=4
# i=1 1    1   1   1 
# i=2 2    2   2   2 
# i=3 3    3   3   3 
# i=4 4    4   4   4


for i in range(1,5):
    for j in range(1,5):
        print(i,end=" ")
    print()



n=1
for i in range(1,5):
    for j in range(1,5):
        print(i,end="\t")
        n=n+1
    print()



# ASCII VALUE
# A=65        a=97        0=48
# B=66        b=98        1=49
# C=67        c=99        2=50

n=65
for i in range(1,5):
    for j in range(1,5):
        print(chr(n),end="\t")
        n=n+1
    print()



for i in range(1,5):
    for j in range(1,i+1):
        print(i,end=" ")
    print()



