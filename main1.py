#take a word and then reverse it 
word = input("enter a word: ")
reverseword = "" 
for i in word:
    reverseword = i+reverseword
print(f"reverseword is {reverseword}")