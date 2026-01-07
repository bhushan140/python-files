
i = 5
while i>0:
   print(i*'*')
   i = i-1

i = 1
rows = 5
while i<=rows:
   space = ' '*(rows -i)
   stars = '*'* i
   print(space+stars)
   i +=1


text = eval(input('enter the text: '))
words = text.split()
vowel = 0
wordcount = 0
longest = ''

i = 0
while i < len(words):
    wordcount+=1
    if len(words[i])> len(longest):
        longest = words[i]
    i += 1

j =0 
while j < len(text):
    if text[j] in 'aeiouAEIOU':
        vowel+=1
    j += 1        

print('total words',wordcount)
print('total vowel', vowel)
print('longest word', longest)
