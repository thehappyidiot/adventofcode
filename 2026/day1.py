from utils.fileutils import readNumbers
import heapq

allItems = readNumbers("day1input.txt")
itemCount = {}

# Initialize the dict
for item in allItems:
    itemCount[item] = 0

# Update count
for item in allItems:
    itemCount[item]+=1

# Heap babyyy
commonitems = heapq.nlargest(3, itemCount.items(), lambda singleItemCount: singleItemCount[1])

# finally
answer = 1
for item in commonitems:
    answer *= item[0]

print(answer)