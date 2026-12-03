# Import the list of possible locations and write your algorithm and run it here
from locations import possible_locations

# print(possible_locations)

# sort by ice cream sales in descending order using merge sort algo
def merge_sort(lst):
    if len(lst) <= 1:
        return lst
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])
    return merge(left, right)

def merge(lst1, lst2):
    result = []
    i = j = 0
    while i < len(lst1) and j < len(lst2):
        if lst1[i]['ice_cream_sales'] > lst2[j]['ice_cream_sales']:
            result.append(lst1[i])
            i += 1
        else:
            result.append(lst2[j])
            j += 1
        
    result.extend(lst1[i:])
    result.extend(lst2[j:])
    return result
    
sorted_by_ice_cream_sales_desc = merge_sort(possible_locations)
print(sorted_by_ice_cream_sales_desc)