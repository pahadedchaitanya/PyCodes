import re
import sys
class Cmnwrd(object):
    def remove_punctuation(self, text):
        return re.sub(r'[^\w\s]', ' ', text)
    def mostCommonWord(self, paragraph, banned):
        paragraph = paragraph.lower()
        paragraph = self.remove_punctuation(paragraph)
        words = paragraph.split()
        count = {}
        for w in words:
            if w in banned:
                continue
            count[w] = count.get(w, 0) + 1
        ans = ""
        mx = 0
        for w in count:
            if count[w] > mx or (count[w] == mx and w > ans):
                mx = count[w]
                ans = w
        return ans

sol = Cmnwrd()
text = input('Enter the text: ')
banlist = list(map(str, input("Enter the Banned Words: ").split()))
print(sol.mostCommonWord(text, banlist))

