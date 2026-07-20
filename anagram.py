s1 = "listen"
s2 = "silent"

freq1 = {}
freq2 = {}

for ch in s1:
    if ch in freq1:
        freq1[ch] += 1
    else:
        freq1[ch] = 1

print(freq1)

for ch in s2:
    if ch in freq2:
        freq2[ch] += 1
    else:
        freq2[ch] = 1

print(freq2)


if freq1 == freq2:
    print("Anagram")
else:
    print("Not Anagram")