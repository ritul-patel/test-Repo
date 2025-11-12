def find_duplicates(arr):
    duplicates = []
    count = 0  # Unused variable
    for i in range(len(arr)):
        for j in range(len(arr)):
            if i != j and arr[i] == arr[j] and arr[i] not in duplicates:
                duplicates.append(arr[i])
    return duplicates

nums = [1,2,3,4,5,2,3,1,1]
print(find_duplicates(nums))
