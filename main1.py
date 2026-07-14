arr = [-4, 6, 2, 0, 0, 1, 1]
print("Full array:", arr)
print("Left of index two:", arr[:2])
print("Right of index two:", arr[3:])
print("left sum at index 2:", sum(arr[3:]))
print("right sum at index 2:",sum(arr[3:]))


print("\nEquilibrium point:")
for i in range (len(arr)):
    if sum (arr[:i]) == sum(arr[i + 1:]):
        print("Index:",i,"element:", arr[i])

nums = [3,6,2,2,56,1,0,9]
target = 10
print("\nGrowing window (start = 1, target =",target,"):")
curr = 0
for j in range(1, len(nums)):
    curr += nums[j]
    print("nums[1 to",j,"]=", nums[1:j+1],"sum =", curr)
    if curr >= target:
        break


print("\nSearching all Windows:")
found = False
for i in range(len(nums)):
    curr+= nums[j]
    if curr == target:
        print("Found! Indexes",i,"to",j,":",nums[i:j+1])
        found = True
        break
    if curr>target:
        break

if not found:
    print("no subarray found")