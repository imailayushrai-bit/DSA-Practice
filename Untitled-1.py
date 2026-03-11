def sqrt_binary_search(x, precision=1e-7):
    if x < 0:
        return None

    if x == 0 or x == 1:
        return x

    left, right = 0, x

    while right - left > precision:
        mid = (left + right) / 2

        if mid * mid > x:
            right = mid
        else:
            left = mid

    return (left + right) / 2


# Example run
print(sqrt_binary_search(26))


def is_prime(n):
    """
    Check if a number is prime.
    Input: Number n
    Output: True if prime, False otherwise
    """
    if n < 2:
        return False
    
    if n == 2:
        return True
    
    if n % 2 == 0:
        return False
    
    # Check odd divisors up to sqrt(n)
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    
    return True


# Example run
print(is_prime(29))  # Output: True


def pythagorean_triplets(limit):
    """
    Generate all Pythagorean triplets with values smaller than the given limit.
    A Pythagorean triplet satisfies: a² + b² = c²
    """
    triplets = []
    
    for a in range(1, limit):
        for b in range(a, limit):
            c_squared = a*a + b*b
            c = int(c_squared ** 0.5)
            
            # Check if c is a perfect square and within limit
            if c * c == c_squared and c < limit:
                triplets.append((a, b, c))
    
    return triplets


# Example run
print("Pythagorean Triplets (limit = 20):")
triplets = pythagorean_triplets(20)
for triplet in triplets:
    print(f"{triplet[0]} {triplet[1]} {triplet[2]}")


def max_marks_per_semester():
    """
    Find the maximum marks scored in each semester.
    Marks should be between 0-100, otherwise display error.
    """
    num_semesters = int(input("Enter no of semester: "))
    
    for sem in range(1, num_semesters + 1):
        num_subjects = int(input(f"Enter no of subjects in {sem} semester: "))
        marks = list(map(int, input(f"Marks obtained in semester {sem}: ").split()))
        
        # Validate marks
        valid = True
        for mark in marks:
            if mark < 0 or mark > 100:
                print("You have entered invalid mark.")
                valid = False
                break
        
        if valid:
            max_mark = max(marks)
            print(f"Maximum mark in {sem} semester: {max_mark}")


# Example run (uncomment to use)
# max_marks_per_semester()


def solve_equation(a, b):
    """
    Solve the equation: a³ + a²b + 2a²b + 2ab² + ab² + b³
    Simplified: a³ + 3a²b + 3ab² + b³ = (a + b)³
    """
    result = a**3 + a**2*b + 2*a**2*b + 2*a*b**2 + a*b**2 + b**3
    return result


# Example run
print(f"solve_equation(2, 3) = {solve_equation(2, 3)}")  # Output: 125 (which is 5³)


def calculate_tyres_in_dealerships():
    """
    Calculate total tyres in each dealership.
    Cars have 4 tyres, Bikes have 2 tyres.
    """
    num_dealerships = int(input("Enter number of dealerships: "))
    
    for i in range(1, num_dealerships + 1):
        cars, bikes = map(int, input(f"Dealership {i} - cars and bikes: ").split())
        total_tyres = (cars * 4) + (bikes * 2)
        print(total_tyres)


# Example run (uncomment to use)
# calculate_tyres_in_dealerships()


def find_minimum_discount_product():
    """
    Find the product(s) with minimum discount offer.
    Input: number of items, then for each item: name,price,discount%
    """
    num_items = int(input("Enter number of items: "))
    
    products = []
    min_discount = float('inf')
    
    for _ in range(num_items):
        item_data = input().strip().split(',')
        name = item_data[0]
        price = float(item_data[1])
        discount_percent = float(item_data[2])
        
        discount_amount = price * (discount_percent / 100)
        products.append((name, discount_amount))
        
        min_discount = min(min_discount, discount_amount)
    
    # Find all products with minimum discount
    min_products = [name for name, discount in products if discount == min_discount]
    
    for product in min_products:
        print(product)


# Example run (uncomment to use)
# find_minimum_discount_product()


# ============ ARRAY-BASED PROBLEMS ============

def find_factors(n):
    """
    Find all factors of a given number.
    If negative, ignore the sign. If zero, return "No Factors".
    """
    n = abs(n)
    if n == 0:
        return "No Factors"
    
    factors = []
    for i in range(1, n + 1):
        if n % i == 0:
            factors.append(i)
    
    return ','.join(map(str, factors))


# Example run
print(find_factors(54))  # Output: 1,2,3,6,9,18,27,54


def rotate_matrix_90(matrix):
    """
    Rotate a 2D matrix by 90 degrees clockwise.
    """
    n = len(matrix)
    # Transpose the matrix
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    
    # Reverse each row
    for i in range(n):
        matrix[i].reverse()
    
    return matrix


# Example run
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("Rotated Matrix:", rotate_matrix_90(matrix))


def binary_search(arr, target):
    """
    Implement binary search to find target in sorted array.
    Returns the index of target, or -1 if not found.
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1


# Example run
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print("Binary Search index of 4:", binary_search(arr, 4))  # Output: 3


def count_occurrences(arr):
    """
    Count the number of times each integer occurs in the array.
    """
    occurrence = {}
    for num in arr:
        occurrence[num] = occurrence.get(num, 0) + 1
    
    for num in sorted(occurrence.keys()):
        print(f"{num} occurs {occurrence[num]} times")


# Example run
arr = [1, 2, 3, 3, 4, 1, 4, 5, 1, 2]
count_occurrences(arr)


def spiral_matrix_traversal(matrix):
    """
    Traverse a matrix in spiral format (clockwise from outside).
    """
    result = []
    top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
    
    while top <= bottom and left <= right:
        # Traverse right
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1
        
        # Traverse down
        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1
        
        # Traverse left
        if top <= bottom:
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1
        
        # Traverse up
        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1
    
    return result


# Example run
matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16], [17, 18, 19, 20]]
print("Spiral Traversal:", spiral_matrix_traversal(matrix))


def second_largest_and_smallest(arr):
    """
    Find the second smallest and second largest element in the array.
    """
    if len(arr) < 2:
        print("Second Smallest : -1")
        print("Second Largest : -1")
        return
    
    sorted_arr = sorted(set(arr))
    
    if len(sorted_arr) < 2:
        print("Second Smallest : -1")
        print("Second Largest : -1")
    else:
        print(f"Second Smallest : {sorted_arr[1]}")
        print(f"Second Largest : {sorted_arr[-2]}")


# Example run
second_largest_and_smallest([1, 2, 4, 7, 7, 5])


def merge_intervals(intervals):
    """
    Merge all overlapping intervals.
    """
    if not intervals:
        return []
    
    intervals.sort()
    merged = [intervals[0]]
    
    for current in intervals[1:]:
        last = merged[-1]
        if current[0] <= last[1]:
            merged[-1] = [last[0], max(last[1], current[1])]
        else:
            merged.append(current)
    
    return merged


# Example run
intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
print("Merged Intervals:", merge_intervals(intervals))


def matrices_identical(matrixA, matrixB):
    """
    Check if two matrices are identical.
    """
    if len(matrixA) != len(matrixB):
        return False
    
    for i in range(len(matrixA)):
        if matrixA[i] != matrixB[i]:
            return False
    
    return True


# Example run
matrixA = [[1, 1, 1, 1], [2, 2, 2, 2], [3, 3, 3, 3], [4, 4, 4, 4]]
matrixB = [[1, 1, 1, 1], [2, 2, 2, 2], [3, 3, 3, 3], [4, 4, 4, 4]]
print("Matrices Identical:", "Yes" if matrices_identical(matrixA, matrixB) else "No")


def reverse_array(arr):
    """
    Reverse the array in-place.
    """
    arr.reverse()
    return arr


# Example run
arr = [5, 4, 3, 2, 1]
print("Reversed Array:", reverse_array(arr))


def kth_largest_element(nums, k):
    """
    Find the kth largest element in the array without sorting.
    Uses a min-heap approach.
    """
    import heapq
    return heapq.nlargest(k, nums)[-1]


# Example run
print("2nd Largest in [3,2,1,5,6,4]:", kth_largest_element([3, 2, 1, 5, 6, 4], 2))


def find_missing_number(nums):
    """
    Find the missing number in range [0, n].
    """
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum


# Example run
print("Missing Number in [3,0,1]:", find_missing_number([3, 0, 1]))


def find_duplicate(arr):
    """
    Find the duplicate number in array of size N+1 with values 1 to N.
    """
    # Using Floyd's Cycle Detection
    slow = fast = arr[0]
    
    while True:
        slow = arr[slow]
        fast = arr[arr[fast]]
        if slow == fast:
            break
    
    slow = arr[0]
    while slow != fast:
        slow = arr[slow]
        fast = arr[fast]
    
    return slow


# Example run
print("Duplicate in [1,3,4,2,2]:", find_duplicate([1, 3, 4, 2, 2]))


def merge_sorted_arrays(nums1, m, nums2, n):
    """
    Merge two sorted arrays into nums1 in-place.
    """
    p1, p2, p = m - 1, n - 1, m + n - 1
    
    while p1 >= 0 and p2 >= 0:
        if nums1[p1] > nums2[p2]:
            nums1[p] = nums1[p1]
            p1 -= 1
        else:
            nums1[p] = nums2[p2]
            p2 -= 1
        p -= 1
    
    while p2 >= 0:
        nums1[p] = nums2[p2]
        p2 -= 1
        p -= 1
    
    return nums1


# Example run
nums1 = [1, 2, 3, 0, 0, 0]
nums2 = [2, 5, 6]
print("Merged Arrays:", merge_sorted_arrays(nums1, 3, nums2, 3))


def rotate_array(nums, k):
    """
    Rotate array to the right by k steps.
    """
    k = k % len(nums)
    nums.reverse()
    nums[:k] = reversed(nums[:k])
    nums[k:] = reversed(nums[k:])
    return nums


# Example run
print("Rotated Array [1,2,3,4,5,6,7], k=3:", rotate_array([1, 2, 3, 4, 5, 6, 7], 3))


def max_product_subarray(nums):
    """
    Find the maximum product subarray.
    """
    if not nums:
        return 0
    
    max_prod = nums[0]
    min_prod = nums[0]
    result = nums[0]
    
    for i in range(1, len(nums)):
        if nums[i] < 0:
            max_prod, min_prod = min_prod, max_prod
        
        max_prod = max(nums[i], max_prod * nums[i])
        min_prod = min(nums[i], min_prod * nums[i])
        
        result = max(result, max_prod)
    
    return result


# Example run
print("Max Product in [2,3,-2,4]:", max_product_subarray([2, 3, -2, 4]))


def count_pairs_with_sum(arr, target):
    """
    Count pairs of integers with given sum.
    """
    count = 0
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                count += 1
    
    return count


# Example run
print("Pairs with sum 6 in [1,5,7,-1,5]:", count_pairs_with_sum([1, 5, 7, -1, 5], 6))


def move_zeros_to_end(nums):
    """
    Move all zeros to the end while maintaining relative order.
    """
    write_ptr = 0
    
    for read_ptr in range(len(nums)):
        if nums[read_ptr] != 0:
            nums[write_ptr], nums[read_ptr] = nums[read_ptr], nums[write_ptr]
            write_ptr += 1
    
    return nums


# Example run
print("Move Zeros [0,1,0,3,12]:", move_zeros_to_end([0, 1, 0, 3, 12]))


def majority_element(nums):
    """
    Find the majority element (appears more than n/2 times).
    Uses Boyer-Moore Voting Algorithm.
    """
    count = 0
    candidate = None
    
    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1
    
    return candidate


# Example run
print("Majority in [3,2,3]:", majority_element([3, 2, 3]))


def intersection_arrays(nums1, nums2):
    """
    Find the intersection of two arrays.
    """
    set1 = set(nums1)
    return list(set1 & set(nums2))


# Example run
print("Intersection of [1,2,2,1] and [2,2]:", intersection_arrays([1, 2, 2, 1], [2, 2]))


# ============ STRING-BASED PROBLEMS ============

def move_hash_to_front(s):
    """
    Move all hashes to the front of the string.
    """
    hashes = s.count('#')
    non_hashes = s.replace('#', '')
    return '#' * hashes + non_hashes


# Example run
print("Move Hash to Front:", move_hash_to_front("Move#Hash#to#Front"))


def get_season(month):
    """
    Get the season name for a given month (1-12).
    """
    if month < 1 or month > 12:
        return "Invalid Month Entered"
    
    if 3 <= month <= 5:
        return "Spring"
    elif 6 <= month <= 8:
        return "Summer"
    elif 9 <= month <= 11:
        return "Autumn"
    else:
        return "Winter"


# Example run
print("Season for month 6:", get_season(6))


def count_valleys(steps):
    """
    Count the number of valleys traversed in a hiking sequence.
    U = up, D = down. Valley is below sea level.
    """
    level = 0
    valleys = 0
    
    for step in steps:
        prev_level = level
        if step == 'U':
            level += 1
        else:
            level -= 1
        
        # Valley is when we go from below to above sea level
        if prev_level < 0 and level == 0:
            valleys += 1
    
    return valleys


# Example run
print("Valleys in UDDDUDUU:", count_valleys("UDDDUDUU"))


def compress_string(s):
    """
    Compress consecutive characters with their count.
    """
    if not s:
        return s
    
    result = []
    i = 0
    
    while i < len(s):
        char = s[i]
        count = 1
        
        while i + count < len(s) and s[i + count] == char:
            count += 1
        
        result.append(char + str(count))
        i += count
    
    return ''.join(result)


# Example run
print("Compress aabbbbeeeeffggg:", compress_string("aabbbbeeeeffggg"))


def reverse_string(s):
    """
    Reverse a string.
    """
    return s[::-1]


# Example run
print("Reverse 'Capgemini':", reverse_string("Capgemini"))


def is_anagram(s, t):
    """
    Check if t is an anagram of s.
    """
    return sorted(s) == sorted(t)


# Example run
print("Is 'nagaram' anagram of 'anagram':", is_anagram("anagram", "nagaram"))


def first_unique_char(s):
    """
    Find the index of the first non-repeating character.
    """
    char_count = {}
    
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
    
    for i, char in enumerate(s):
        if char_count[char] == 1:
            return i
    
    return -1


# Example run
print("First unique char in 'leetcode':", first_unique_char("leetcode"))


def is_palindrome(s):
    """
    Check if a string is a palindrome.
    """
    s = s.lower().replace(" ", "")
    return s == s[::-1]


# Example run
print("Is 'abba' palindrome:", is_palindrome("abba"))


def longest_palindromic_substring(s):
    """
    Find the longest palindromic substring.
    """
    if not s:
        return ""
    
    def expand_around_center(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]
    
    longest = ""
    
    for i in range(len(s)):
        # Odd length palindromes
        pal1 = expand_around_center(i, i)
        if len(pal1) > len(longest):
            longest = pal1
        
        # Even length palindromes
        pal2 = expand_around_center(i, i + 1)
        if len(pal2) > len(longest):
            longest = pal2
    
    return longest


# Example run
print("Longest palindrome in 'babad':", longest_palindromic_substring("babad"))


def longest_common_prefix(strs):
    """
    Find the longest common prefix among strings.
    """
    if not strs:
        return ""
    
    for i in range(len(strs[0])):
        char = strs[0][i]
        
        for j in range(1, len(strs)):
            if i >= len(strs[j]) or strs[j][i] != char:
                return strs[0][:i]
    
    return strs[0]


# Example run
print("Longest common prefix:", longest_common_prefix(["flower", "flow", "flight"]))


def string_rotation(s, goal):
    """
    Check if s can become goal after some shifts.
    """
    if len(s) != len(goal):
        return False
    
    return goal in s + s


# Example run
print("Is 'cdeab' rotation of 'abcde':", string_rotation("abcde", "cdeab"))


def longest_substring_without_repeating(s):
    """
    Find the length of longest substring without repeating characters.
    """
    char_index = {}
    max_length = 0
    start = 0
    
    for end in range(len(s)):
        if s[end] in char_index and char_index[s[end]] >= start:
            start = char_index[s[end]] + 1
        
        char_index[s[end]] = end
        max_length = max(max_length, end - start + 1)
    
    return max_length


# Example run
print("Longest substring without repeating in 'abcabcbb':", longest_substring_without_repeating("abcabcbb"))


# ============ LINKED LIST PROBLEMS ============

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_linked_list(head):
    """
    Reverse a singly linked list.
    """
    prev = None
    current = head
    
    while current:
        next_temp = current.next
        current.next = prev
        prev = current
        current = next_temp
    
    return prev


def detect_cycle(head):
    """
    Detect if a linked list has a cycle using Floyd's algorithm.
    """
    if not head or not head.next:
        return False
    
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return True
    
    return False


def find_middle_node(head):
    """
    Find the middle node of a linked list.
    If two middle nodes, return the second one.
    """
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    
    return slow


def merge_sorted_linked_lists(list1, list2):
    """
    Merge two sorted linked lists.
    """
    dummy = ListNode(0)
    current = dummy
    
    while list1 and list2:
        if list1.val < list2.val:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next
        current = current.next
    
    current.next = list1 if list1 else list2
    return dummy.next


# Example helper: create linked list from array
def create_linked_list(arr):
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for val in arr[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


# Example helper: convert linked list to array for printing
def linked_list_to_array(head):
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


print("All 42 DSA solutions have been added to the file!")

