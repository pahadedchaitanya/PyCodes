class Solutions(object):
     def reverseOnlyLetters(self, s):
          s = list(s)
          i = 0
          j = len(s) - 1
          while i < j:
               if not s[i].isalpha():
                    i += 1
               elif not s[j].isalpha():
                    j -= 1
               else:
                    s[i], s[j] = s[j], s[i]
                    i += 1
                    j -= 1
          s = "".join(s)
          return s

obj = Solutions()
s = obj.reverseOnlyLetters("Test1ng-Leet=code-Q!")
print(s)
