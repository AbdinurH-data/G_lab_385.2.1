# Starting array
tools = ['Laptop', 'Monitor', 'Keyboard', 'Mouse']

# print laptop out of our list
print(tools[0])

# print out the Mouse from the list
print(tools[-1])

# remove monitor and keyboard from my list but save it into a new list
removed_items = tools[1:3]
print(removed_items)

# Replaced monitor with webcam
tools[1] = 'Webcam'
print(tools)

# Add a desk to our list
tools.append('Desk')
print(tools)

# add headphone in the list at 1st index
tools.insert(1, 'Headphones')
print(tools)

# Remove keyboard from the list
tools.remove('Keyboard')
print(tools)

# figure out how many items are in the list

numOfItems = len(tools)
print(numOfItems)

# Pass by reference 
og_list = [1, 2, 3]

# This is not creating a copy
new_reference = og_list

new_reference.append(4)

print('og_list:', og_list)
print('new_reference:', new_reference)
print(og_list ==  new_reference)

# Deep copies
new_deep_copy = og_list.copy()
new_deep_copy.append(13)



# Part 3
# Lists and Functions
recent_first = [1989, 1991, 1997, 2000]
recent_last = [2022, 2018, 2016, 2011]

def reorder_years(recentFirst, recentLast):
    recentLast.reverse()
    recentFirst.extend(recent_last)
    return recentFirst
reorder_years(recent_first,recent_last)

print(recent_first)


