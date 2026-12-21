def remove(s):
    n = int(input())
    a = ""
    for i in range(len(s)):
        if i != n:
            a = a + s[i]
    return a

s = input()
print(remove(s))
