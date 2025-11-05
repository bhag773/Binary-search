#binary search
wlist = [2, 5, 9, 11, 14, 16, 21, 24, 27, 30, 32]
found = False
search_term = 24

#first and last pointers
first = 0
last = len(wlist) -1


while (found == False and last >= first):
    mid =(first + last) // 2

    if search_term == wlist[mid]:
        found = True
        break
    else:
        if search_term > wlist[mid]:
            first = mid+1
        elif (search_term < wlist[mid]):
            last = mid-1

if found == True:
    print("Found data item")
else:
     print("Not found data item")
        
    
    
