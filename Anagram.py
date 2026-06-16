str1="listen"
str2="Silent"
t1 = str1.lower()
t2 = str2.lower()
if sorted(t1) == sorted(t2):
    print("Anagrams")
else:
    print("not anagram")
