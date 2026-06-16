str1 = "Madam"
l=0
r=len(str1)-1
while l<r:
    if str1[l].lower()==str1[r].lower():
        print("true")
        break
    l+=1
    r-=1
else:
    print("false")
    