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
scarceItems = heapq.nsmallest(3, itemCount.items(), lambda singleItemCount: singleItemCount[1])

# finally
commonProduct = 1
for item in commonitems:
    commonProduct *= item[0]

scarceProduct = 1
for item in scarceItems:
    scarceProduct *= item[0]

print("Product of common items:", commonProduct)
print("Product of scarce items:", scarceProduct)