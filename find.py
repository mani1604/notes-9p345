s1 = "Python is fun"
s2 = "fun"

n1 = len(s1)
n2 = len(s2)

for i in range(n1):
    if s1[i:i+n2] == s2:
        print(i)
        break
else:
    print(-1)

