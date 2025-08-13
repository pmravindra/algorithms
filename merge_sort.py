# Merge sort runs on O(n(log(n))) time complexity!  There are log(n) levels of recursion, and the merge is n time complexity.

def merge_sort (x):

    # Declare length
    n = len(x)

    # Conditional statement for lists of length <= 0
    if n <= 1:
        return x
    
    else:

        # Declare midpoint
        midpoint = (n//2)
        
        # Create list from position 0 to midpoint
        list_one = x[0:midpoint]

        # Create list from midpoint to n
        list_two = x[midpoint:n]

        # Recursive calls to sort the two lists
        sorted_list_one = merge_sort(list_one)
        sorted_list_two = merge_sort(list_two)

        # Initalize merged list
        merged_list = []

        # List One pointer
        i = 0

        # List Two pointer
        j = 0

        # Merge lists
        while i < len(sorted_list_one) or j < len(sorted_list_two):
            # Case when list one is depleted
            if i >= len(sorted_list_one):
                merged_list.append(sorted_list_two[j])
                j+=1
            # Case when list two is depleted
            elif j >= len(sorted_list_two):
                merged_list.append(sorted_list_one[i])
                i+=1
            # Pointer 1 element is less than pointer 2 element
            elif sorted_list_one[i] < sorted_list_two[j]:
                merged_list.append(sorted_list_one[i])
                i += 1
            # Pointer 2 element is less than pointer 1 element
            else:
                merged_list.append(sorted_list_two[j])
                j += 1
        return merged_list

        

        
y = [9, 5, 3, 24, 16]
print(merge_sort(y))