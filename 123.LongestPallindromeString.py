def LongestPallindrome(s):
    p = []
    for i,j in zip( range(len(s)), range(len(s),0,-1)):
        if p is [] and s[i] == s[j]:
            p.append