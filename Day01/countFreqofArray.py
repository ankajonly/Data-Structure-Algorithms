def count_freq(arr, n):
    freq = dict() #empty dictionary to store frequency

    #counting frequency of each element
    for i in range(n):
        if arr[i] not in freq:
            freq[arr[i]] = 0
        freq[arr[i]] +=1
        
    #traversing the freq
    for x in freq:
        print(x, freq[x])

#input array 
arr = [2, 4, 7,5, 4, 2, 8, 4, 2]
n = len(arr)

#function call 
count_freq(arr, n)