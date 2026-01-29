'''wap to find frequency of numbers from a given list marks=[12,42,56,53,64,56] constraint =O(n)'''
nums = list(map(int, input("Enter numbers: ").split()))
freq={}
for i in nums:
    if i in nums:
        freq[i]=+1
    else:
        freq[i]=1
print(freq)    

'''    freq[i]=freq.get(i,0)+1
print(freq)'''    
