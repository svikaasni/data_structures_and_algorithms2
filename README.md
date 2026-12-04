s# LeetCode 49 – Group Anagrams

## Problem Statement
Given an array of strings `strs`, group all anagrams together. Anagrams are words that contain the same characters with the same frequency but may appear in a different order.

Return the grouped anagrams in any order.

## Approach: Hash Map + Sorting

The solution uses a dictionary to group words based on their sorted character representation.

1. Create an empty dictionary called `groups`.
2. Iterate through each word in the input list.
3. Sort the characters of the word alphabetically.
4. Use the sorted word as the dictionary key.
5. Append the original word to the corresponding group.
6. Return all dictionary values as a list.

## Python Solution

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            key = ''.join(sorted(word))

            if key not in groups:
                groups[key] = []

            groups[key].append(word)

        return list(groups.values())
```

## Example 1

**Input:**
```python
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
```

**Output:**
```python
[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
```

**Explanation:**

- `"eat"`, `"tea"`, and `"ate"` are anagrams.
- `"tan"` and `"nat"` are anagrams.
- `"bat"` forms a separate group.

## Example 2

**Input:**
```python
strs = [""]
```

**Output:**
```python
[[""]]
```

## Example 3

**Input:**
```python
strs = ["a"]
```

**Output:**
```python
[["a"]]
```

## Complexity Analysis

Let:
- `n` = Number of strings.
- `k` = Maximum length of a string.

- **Time Complexity:** O(n × k log k) – Each string is sorted before grouping.
- **Space Complexity:** O(n × k) – Stores the dictionary keys and grouped strings.

## Key Concepts
- Hash Maps (Dictionaries)
- String Manipulation
- Sorting
- Anagram Detection
- Grouping Elements

## LeetCode Details
- **Problem Number:** 49
- **Problem Name:** Group Anagrams
- **Difficulty:** Medium
- **Language:** Python
- **Topics:** Array, Hash Table, String, Sorting


---

# LeetCode 3331 – Find Subtree Sizes After Changes

## Problem Statement

You are given:
- An integer array `parent`, where `parent[i]` represents the parent of node `i` in a rooted tree.
- A string `s`, where `s[i]` represents the character assigned to node `i`.

For every node, find the nearest ancestor (excluding itself) having the same character. If such an ancestor exists, change the node's parent to that ancestor.

After performing all parent changes simultaneously, return an array `answer`, where `answer[i]` represents the size of the subtree rooted at node `i`.

## Approach: DFS + Hash Map + Tree Construction

The solution uses three main steps.

### 1. Build the Original Tree
- Create an adjacency list using the `parent` array.
- Store the children of each node.

### 2. Find the Nearest Matching Ancestor
- Perform an iterative DFS traversal.
- Maintain a dictionary called `last` to track the nearest ancestor for each character.
- If the current node has an ancestor with the same character, update its parent.
- Otherwise, retain its original parent.
- Restore the dictionary values during backtracking to maintain the correct ancestor information for different branches.

### 3. Calculate Subtree Sizes
- Construct a new tree using the updated parent relationships.
- Traverse the modified tree.
- Initialize every node's subtree size to `1`.
- Process nodes in reverse traversal order and add the sizes of their child subtrees.

## Python Solution

```python
class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(parent)

        children = [[] for _ in range(n)]

        for i in range(1, n):
            children


---

LeetCode 1352 – Product of the Last K Numbers

Difficulty: Medium
Topics: Array, Design, Prefix Product

Problem Description

Design a data structure that supports two operations:

- "add(num)": Adds an integer "num" to the stream.
- "getProduct(k)": Returns the product of the last "k" numbers in the stream.

If the last "k" numbers contain zero, return "0".

Approach: Prefix Product

Maintain an array of prefix products to calculate the product of the last "k" elements efficiently.

Algorithm

1. Initialize the prefix product array with "[1]".
2. When adding a number:
   - If the number is "0", reset the prefix array to "[1]".
   - Otherwise, multiply it by the previous prefix product and append the result.
3. When calculating the product of the last "k" numbers:
   - If "k >= len(prefix)", return "0" because the range contains a zero.
   - Otherwise, divide the latest prefix product by the prefix product before the last "k" elements.

Python Solution

class ProductOfNumbers:

    def __init__(self):
        self.prefix = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.prefix = [1]
        else:
            self.prefix.append(self.prefix[-1] * num)

    def getProduct(self, k: int) -> int:
        if k >= len(self.prefix):
            return 0

        return self.prefix[-1] // self.prefix[-k-1]

Example

Input:

add(3)
add(0)
add(2)
add(5)
add(4)
getProduct(2)
getProduct(3)
getProduct(4)

Output:

20
40
0

Complexity Analysis

Operation| Time Complexity
"add(num)"| O(1)
"getProduct(k)"| O(1)

Space Complexity: O(n), where "n" is the number of elements stored since the most recent zero.

Key Learnings

- Understanding prefix products.
- Applying cumulative multiplication.
- Handling zero efficiently by resetting the prefix array.
- Optimizing range product queries to O(1) time.

Key Concept

The product of the last "k" elements can be calculated using:

[
Product = \frac{Prefix[n]}{Prefix[n-k]}
]

This approach avoids repeatedly multiplying the last "k" elements and provides an efficient solution.

---


LeetCode 3411 – Maximum Subarray With Equal Products

Problem

Given an integer array "nums", find the maximum length of a contiguous subarray where the product of all elements is equal to the product of the GCD and LCM of all elements.

Approach: Brute Force

1. Initialize "ans = 0" to store the maximum valid subarray length.
2. Iterate through the array using index "i" as the starting point.
3. Initialize:
   - "prod = 1" – product of elements.
   - "g = 0" – GCD of elements.
   - "l = 1" – LCM of elements.
4. Extend the subarray using index "j".
5. Update the product, GCD and LCM for every new element.
6. Check whether "prod == g * l".
7. If the condition is satisfied, update the maximum length.
8. Return the maximum length.

Python Code

from math import gcd, lcm

class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            prod = 1
            g = 0
            l = 1

            for j in range(i, n):
                prod *= nums[j]
                g = gcd(g, nums[j])
                l = lcm(l, nums[j])

                if prod == g * l:
                    ans = max(ans, j - i + 1)

        return ans

Complexity Analysis

- Time Complexity: O(n² × log M), where "n" is the array length and "M" is the maximum element.
- Space Complexity: O(1), as only a constant number of variables are used.

Key Concepts

- Arrays
- Brute Force
- Nested Loops
- GCD (Greatest Common Divisor)
- LCM (Least Common Multiple)
- Subarrays

Key Learning

This problem demonstrates how to explore all contiguous subarrays while maintaining their product, GCD and LCM incrementally instead of recalculating them from scratch.


---


LeetCode 3934 – Smallest Unique Subarray

Problem

Find the minimum length of a subarray that occurs exactly once in the given array.

Approach

Binary Search + Sliding Window + Double Rolling Hash

1. Binary Search: Search for the minimum valid subarray length.
2. Sliding Window: Generate all contiguous subarrays of a fixed length efficiently.
3. Rolling Hash: Calculate and update hash values without repeatedly processing entire subarrays.
4. Frequency Map: Store the frequency of each subarray hash and check whether any subarray occurs exactly once.
5. If a unique subarray exists, search for a smaller length; otherwise, search for a larger length.

Python Solution

- Uses two independent hash functions to reduce collision probability.
- Updates window hashes in constant time.
- Uses a dictionary to track subarray frequencies.

Complexity Analysis

- Time Complexity: O(n log n)
- Space Complexity: O(n)

Where "n" is the length of the input array.

Key Concepts

- Binary Search on Answer
- Sliding Window
- Rolling Hash
- Hash Maps
- Subarray Frequency Counting

Learning Outcome

This problem demonstrates how binary search can optimize minimum-length problems when validity is monotonic. Combining sliding windows and rolling hashes allows efficient comparison of contiguous subarrays.


---

LeetCode 3360 – Stone Removal Game

Problem Description

Alice and Bob play a game starting with "n" stones.

- Alice starts by removing 10 stones.
- Bob removes 9 stones.
- Alice removes 8 stones.
- Bob removes 7 stones.
- The number of stones to remove decreases by 1 after every turn.
- A player loses if they cannot remove the required number of stones.

The task is to determine whether Alice wins.

Approach: Simulation

1. Initialize "turn = 10", representing the first number of stones Alice must remove.
2. Check whether the remaining stones are sufficient for the current turn.
3. If sufficient, subtract the required stones.
4. Decrease "turn" by 1 after every successful move.
5. Continue until a player cannot make their move.
6. Determine the winner based on whose turn it is.

Python Solution

class Solution:
    def canAliceWin(self, n: int) -> bool:
        turn = 10

        while n >= turn:
            n -= turn
            turn -= 1

        return turn % 2 == 1

Example

Input:

n = 12

Output:

True

Explanation:

- Alice removes 10 stones. Remaining = 2.
- Bob needs to remove 9 stones but only 2 remain.
- Bob cannot make the move, so Alice wins.

Complexity Analysis

- Time Complexity: O(1) – At most 10 iterations.
- Space Complexity: O(1) – Uses only constant extra space.

Key Concepts

- Simulation
- While Loop
- Alternating Turns
- Conditional Logic

Learning Outcome

This problem demonstrates how to simulate a turn-based game using a loop and track alternating player turns to determine the winner.

---

LeetCode 3946 – Maximum Number of Items From Sale I

Problem

Given a list of items, where each item contains a factor and a price, and a limited budget, find the maximum number of items that can be obtained.

When purchasing an item type for the first time, additional free items are received based on the divisibility of their factors. Further purchases of the same type do not provide additional free items.

Approach: Dynamic Programming (DP)

1. Iterate through each item and calculate the number of free items obtained from its first purchase.
2. Maintain a DP array to track the maximum number of items obtainable for each budget.
3. Consider two possibilities:
   - First purchase: Gain the purchased item and all eligible free items.
   - Additional purchase: Gain only one item.
4. Update the DP array by choosing the maximum result.
5. Return the maximum number of items obtainable within the budget.

Complexity Analysis

- Time Complexity: O(n² + n × B)
- Space Complexity: O(B)

Where:

- "n" = Number of item types
- "B" = Available budget

Key Concepts

- Dynamic Programming
- 0/1 Knapsack
- Unbounded Knapsack
- Divisibility
- Space Optimization

Language

Python 3


---

LeetCode 3947 – Maximum Number of Items From Sale II

Problem

Find the maximum number of items that can be obtained within a given budget, considering both purchased items and free items earned through divisibility-based offers.

Approach: Greedy + Sorting + Frequency Array

1. Frequency Counting: Count the occurrences of each factor using a frequency array.
2. Divisibility Calculation: Calculate how many other item types can be unlocked by each factor using its multiples.
3. Sorting: Sort all items by their prices in ascending order.
4. Greedy Selection: Prioritize items that provide an additional free item and are cheaper than twice the minimum item price.
5. Budget Utilization: Use the remaining budget to purchase the cheapest available item.

Python Solution

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        freq = [0] * (n + 1)

        for factor, price in items:
            freq[factor] += 1

        gain = [0] * (n + 1)

        for i in range(1, n + 1):
            for j in range(i, n + 1, i):
                gain[i] += freq[j]
            gain[i] -= 1

        min_price = min(price for factor, price in items)

        items.sort(key=lambda x: x[1])

        answer = 0

        for factor, price in items:
            if price >= 2 * min_price:
                break

            if gain[factor] <= 0:
                continue

            count = min(gain[factor], budget // price)

            answer += 2 * count
            budget -= count * price

        answer += budget // min_price

        return answer

Complexity Analysis

- Time Complexity: O(n log n)
- Space Complexity: O(n)

Key Concepts

- Greedy Algorithm
- Sorting
- Frequency Array
- Divisibility and Multiples
- Budget Optimization

Learning Outcome

This problem demonstrates how greedy selection, frequency counting, and divisibility properties can be combined to optimize resource allocation under a budget constraint.

Tags

"LeetCode" "Python" "Greedy" "Sorting" "Frequency Array" "Number Theory" "Optimization"


---

# LeetCode 2076 – Process Restricted Friend Requests

## Problem
Given `n` people, a list of friendship restrictions, and a list of friendship requests, determine whether each request can be accepted without violating any restrictions.

Two people cannot belong to the same connected friendship group if they are restricted from becoming friends.

Return a boolean array where:
- `True` indicates the request is accepted.
- `False` indicates the request is rejected.

## Approach: Disjoint Set Union (DSU)

Use the Union-Find data structure to maintain friendship groups.

### Algorithm
1. Initialize each person as their own parent.
2. Implement `find()` with path compression to identify the representative of each group.
3. Implement `union()` using rank to merge groups efficiently.
4. Process each friendship request:
   - Find the representatives of both people.
   - If they already belong to the same group, accept the request.
   - Otherwise, check every restriction.
   - If accepting the request connects a restricted pair, reject it.
   - Otherwise, merge both groups.
5. Return the resulting boolean array.

## Python Code

```python
class Solution:
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px == py:
                return

            if rank[px] < rank[py]:
                parent[px] = py
            elif rank[px] > rank[py]:
                parent[py] = px
            else:
                parent[py] = px
                rank[px] += 1

        ans = []

        for u, v in requests:
            pu = find(u)
            pv = find(v)

            if pu == pv:
                ans.append(True)
                continue

            valid = True

            for x, y in restrictions:
                px = find(x)
                py = find(y)

                if (pu == px and pv == py) or (pu == py and pv == px):
                    valid = False
                    break

            ans.append(valid)

            if valid:
                union(pu, pv)

        return ans
```

## Complexity Analysis

- **Time Complexity:** O(N + Q × R × α(N))
- **Space Complexity:** O(N)

Where:
- N = Number of people
- Q = Number of friendship requests
- R = Number of restrictions
- α(N) = Inverse Ackermann function.

## Key Concepts
- Disjoint Set Union (DSU)
- Union-Find
- Path Compression
- Union by Rank
- Connected Components
- Graph Connectivity

## Key Takeaway
DSU efficiently manages connected friendship groups. Before merging two groups, check whether the merge would violate any existing restriction.

**LeetCode:** 2076 – Process Restricted Friend Requests  
**Difficulty:** Hard  
**Language:** Python 3


---

# LeetCode 51 – N-Queens

## Problem
Given an integer `n`, place `n` queens on an `n × n` chessboard such that no two queens attack each other.

Queens cannot share the same:
- Row
- Column
- Diagonal

Return all distinct valid board arrangements.

## Approach: Backtracking

Use backtracking to explore all possible queen placements while ensuring that every placement is valid.

### Algorithm
1. Initialize an empty `n × n` chessboard.
2. Place queens row by row.
3. Use sets to track occupied columns and diagonals.
4. Check whether the current position is safe:
   - Column: `col`
   - Main diagonal: `row - col`
   - Anti-diagonal: `row + col`
5. If the position is valid, place the queen and recursively process the next row.
6. Backtrack by removing the queen and updating the sets.
7. When all `n` queens are placed, store the board configuration.

## Python Code

```python
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        result = []
        board = [["."] * n for _ in range(n)]

        cols = set()
        diag1 = set()
        diag2 = set()

        def backtrack(row):

            if row == n:
                result.append(["".join(r) for r in board])
                return

            for col in range(n):

                if col in cols or (row - col) in diag1 or (row + col) in diag2:
                    continue

                board[row][col] = "Q"
                cols.add(col)
                diag1.add(row - col)
                diag2.add(row + col)

                backtrack(row + 1)

                board[row][col] = "."
                cols.remove(col)
                diag1.remove(row - col)
                diag2.remove(row + col)

        backtrack(0)

        return result
```

## Complexity Analysis

- **Time Complexity:** Approximately O(N! × N), including the cost of storing board configurations.
- **Space Complexity:** O(N²) for the chessboard, excluding the output. Auxiliary space is O(N) for recursion and tracking sets.

## Key Concepts
- Backtracking
- Recursion
- Hash Sets
- Diagonal Identification
- Constraint Satisfaction

## Key Takeaway
Backtracking explores possible queen placements and reverses invalid choices to find all valid arrangements. Using sets makes checking columns and diagonals efficient.

**LeetCode:** 51 – N-Queens  
**Difficulty:** Hard  
**Language:** Python 3

---

# LeetCode 53 – Maximum Subarray

## Problem
Given an integer array `nums`, find the contiguous subarray with the largest sum and return its sum.

A subarray must contain at least one element.

## Approach: Kadane's Algorithm

Use Kadane's Algorithm to find the maximum subarray sum efficiently.

### Algorithm
1. Initialize `current_sum` and `max_sum` with the first element.
2. Traverse the array from the second element.
3. At each position, decide whether to:
   - Start a new subarray from the current element.
   - Extend the existing subarray by adding the current element.
4. Update `current_sum` with the maximum of these two choices.
5. Update `max_sum` whenever a larger sum is found.
6. Return `max_sum`.

### Formula

```python
current_sum = max(nums[i], current_sum + nums[i])
max_sum = max(max_sum, current_sum)
```

## Python Code

```python
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        current_sum = nums[0]
        max_sum = nums[0]

        for i in range(1, len(nums)):

            current_sum = max(nums[i], current_sum + nums[i])

            max_sum = max(max_sum, current_sum)

        return max_sum
```

## Example

**Input:**
```python
nums = [-2,1,-3,4,-1,2,1,-5,4]
```

**Output:**
```python
6
```

**Explanation:**

The contiguous subarray `[4, -1, 2, 1]` produces the maximum sum of `6`.

## Complexity Analysis

- **Time Complexity:** O(N) – The array is traversed only once.
- **Space Complexity:** O(1) – Only two variables are used.

## Key Concepts
- Arrays
- Dynamic Programming
- Kadane's Algorithm
- Greedy Approach
- Maximum Subarray Sum

## Key Takeaway
Kadane's Algorithm efficiently finds the maximum contiguous subarray sum by deciding whether to extend the current subarray or start a new one.

**LeetCode:** 53 – Maximum Subarray  
**Difficulty:** Medium  
**Language:** Python 3


---

# LeetCode 54 – Spiral Matrix

## Problem
Given an `m × n` matrix, return all its elements in spiral order.

The traversal follows four directions:
1. Left to Right
2. Top to Bottom
3. Right to Left
4. Bottom to Top

Repeat the process until every element is visited.

## Approach: Boundary Traversal

Use four pointers to represent the boundaries of the matrix.

### Algorithm
1. Initialize four boundaries:
   - `top = 0`
   - `bottom = len(matrix) - 1`
   - `left = 0`
   - `right = len(matrix[0]) - 1`
2. Traverse the top row from left to right and increment `top`.
3. Traverse the right column from top to bottom and decrement `right`.
4. If rows remain, traverse the bottom row from right to left and decrement `bottom`.
5. If columns remain, traverse the left column from bottom to top and increment `left`.
6. Repeat until all boundaries cross.
7. Return the resulting list.

## Python Code

```python
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        result = []

        top = 0
        bottom = len(matrix) - 1
        left = 0
        right = len(matrix[0]) - 1

        while top <= bottom and left <= right:

            # Left to right
            for i in range(left, right + 1):
                result.append(matrix[top][i])
            top += 1

            # Top to bottom
            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1

            # Right to left
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    result.append(matrix[bottom][i])
                bottom -= 1

            # Bottom to top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1

        return result
```

## Example

**Input:**
```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

**Output:**
```python
[1, 2, 3, 6, 9, 8, 7, 4, 5]
```

**Explanation:**

The matrix is traversed layer by layer in clockwise spiral order.

## Complexity Analysis

- **Time Complexity:** O(M × N) – Every element is visited exactly once.
- **Space Complexity:** O(1) auxiliary space, excluding the output list.

## Key Concepts
- 2D Arrays
- Matrix Traversal
- Boundary Manipulation
- Simulation
- Nested Loops

## Key Takeaway
Using four boundaries (`top`, `bottom`, `left`, `right`) allows efficient spiral traversal without revisiting elements. Boundary conditions prevent duplicate elements, especially for single-row and single-column matrices.

**LeetCode:** 54 – Spiral Matrix  
**Difficulty:** Medium  
**Language:** Python 3

---


LeetCode 1357 – Apply Discount Every n Orders

Problem

Design a Cashier class that calculates the total bill for customers and applies a discount to every nth customer.

Approach: HashMap + Counter

1. Create a dictionary to store product IDs and their corresponding prices.
2. Initialize a customer counter to zero.
3. Increment the counter whenever "getBill()" is called.
4. Calculate the total bill by multiplying each product's price by its quantity.
5. Check whether the customer count is divisible by "n".
6. If divisible, apply the specified discount.
7. Return the final bill.

Python Code

class Cashier:

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.count = 0

        self.price_map = {}

        for i in range(len(products)):
            self.price_map[products[i]] = prices[i]

    def getBill(self, product, amount):
        self.count += 1

        total = 0

        for i in range(len(product)):
            total += self.price_map[product[i]] * amount[i]

        if self.count % self.n == 0:
            total = total * (100 - self.discount) / 100

        return total

Example

Input:

cashier = Cashier(
    3, 50,
    [1, 2, 3, 4, 5, 6, 7],
    [100, 200, 300, 400, 300, 200, 100]
)

print(cashier.getBill([1, 2], [1, 2]))
print(cashier.getBill([3, 7], [1, 1]))
print(cashier.getBill([1, 2], [1, 2]))

Output:

500.0
400.0
250.0

Complexity Analysis

Let:

- P = Number of products.
- M = Number of products purchased by a customer.

Operation| Time Complexity
Constructor| O(P)
getBill()| O(M)
Space Complexity| O(P)

Key Concepts

- Dictionary: Stores product IDs and prices for efficient lookup.
- Counter: Tracks the number of customers.
- Modulo Operator (%): Identifies every nth customer.
- Discount Calculation: Calculates the bill after reducing the specified percentage.

Key Takeaway

This problem demonstrates how to combine a dictionary and a counter to implement a cashier system with periodic discounts.

LeetCode: 1357
Difficulty: Medium
Topics: Design, Hash Table, Array

---

# LeetCode 1201 – Ugly Number III

## Problem Statement
Given four integers `n`, `a`, `b`, and `c`, return the `n`th positive integer that is divisible by at least one of `a`, `b`, or `c`.

## Approach: Binary Search + LCM + Inclusion-Exclusion Principle

### Explanation
1. **LCM Calculation:** Calculate the LCM of every pair of divisors and all three divisors to avoid duplicate counting.
2. **Counting Function:** Use the Inclusion-Exclusion Principle to count how many numbers up to `mid` are divisible by at least one of `a`, `b`, or `c`.
3. **Binary Search:** Search for the smallest number whose ugly number count is greater than or equal to `n`.
4. **Return Result:** The smallest valid number is the required nth ugly number.

### Python Code

```python
import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        def lcm(x, y):
            return x // math.gcd(x, y) * y

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count(x):
            return (x // a + x // b + x // c
                    - x // ab - x // bc - x // ac
                    + x // abc)

        left, right = 1, 2 * 10**9

        while left < right:
            mid = (left + right) // 2

            if count(mid) >= n:
                right = mid
            else:
                left = mid + 1

        return left
```

## Example

**Input:**
```python
n = 3
a = 2
b = 3
c = 5
```

**Output:**
```python
4
```

**Explanation:**

The ugly numbers are `2, 3, 4, 5, 6, 8, 9, 10...`

The third ugly number is `4`.

## Complexity Analysis

- **Time Complexity:** `O(log(2 × 10⁹))` – Binary search with constant-time counting.
- **Space Complexity:** `O(1)` – Uses a constant amount of extra space.

## Concepts Used
- Binary Search on Answer
- Greatest Common Divisor (GCD)
- Least Common Multiple (LCM)
- Inclusion-Exclusion Principle
- Mathematical Counting

## Key Learning
This problem demonstrates how binary search can efficiently find the nth number satisfying a divisibility condition without generating all valid numbers individually.

**LeetCode Difficulty:** Hard  
**Problem Number:** 1201


---

# LeetCode 912 – Sort an Array

## Problem Statement
Given an array of integers `nums`, sort the array in ascending order and return it.

## Approach: Merge Sort

### Explanation
Merge Sort is a Divide and Conquer algorithm.

1. **Divide:** Split the array into two halves.
2. **Recursion:** Continue dividing each half until individual elements remain.
3. **Merge:** Compare elements from both halves and merge them in sorted order.
4. **Return:** Continue merging until the entire array is sorted.

### Python Code

```python
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        if len(nums) <= 1:
            return nums

        mid = len(nums) // 2

        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])

        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])

        return result
```

## Example

**Input:**
```python
nums = [5, 2, 3, 1]
```

**Output:**
```python
[1, 2, 3, 5]
```

**Explanation:**

The array is divided into smaller subarrays, individually sorted, and merged to produce the final sorted array.

## Complexity Analysis

- **Time Complexity:** `O(n log n)` – The array is divided into log n levels, with O(n) work at each level.
- **Space Complexity:** `O(n)` – Additional space is required for temporary arrays during merging.

## Concepts Used
- Merge Sort
- Divide and Conquer
- Recursion
- Two Pointers
- Array Manipulation

## Key Learning
Merge Sort is an efficient sorting algorithm that guarantees O(n log n) time complexity in the best, average, and worst cases.

**LeetCode Difficulty:** Medium  
**Problem Number:** 912


---

# LeetCode 75 – Sort Colors

## Problem Statement
Given an array `nums` containing only `0`, `1`, and `2`, sort the array in-place so that elements of the same value are adjacent in ascending order.

- `0` represents Red.
- `1` represents White.
- `2` represents Blue.

## Approach: Dutch National Flag Algorithm

### Explanation
The Dutch National Flag Algorithm uses three pointers to sort the array in a single traversal.

1. **Low:** Maintains the position for `0`.
2. **Mid:** Tracks the current element.
3. **High:** Maintains the position for `2`.

### Algorithm
- If `nums[mid] == 0`, swap `nums[low]` and `nums[mid]`, then increment both pointers.
- If `nums[mid] == 1`, increment `mid`.
- If `nums[mid] == 2`, swap `nums[mid]` and `nums[high]`, then decrement `high`.
- Continue until `mid > high`.

### Python Code

```python
class Solution:
    def sortColors(self, nums: List[int]) -> None:

        low = 0
        mid = 0
        high = len(nums) - 1

        while mid <= high:

            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1

            elif nums[mid] == 1:
                mid += 1

            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1
```

## Example

**Input:**
```python
nums = [2, 0, 2, 1, 1, 0]
```

**Output:**
```python
[0, 0, 1, 1, 2, 2]
```

**Explanation:**

The three-pointer technique groups all `0`s first, followed by `1`s and then `2`s, without using extra sorting space.

## Complexity Analysis

- **Time Complexity:** `O(n)` – The array is traversed only once.
- **Space Complexity:** `O(1)` – Sorting is performed in-place using three pointers.

## Concepts Used
- Dutch National Flag Algorithm
- Three Pointers
- Array Manipulation
- In-place Sorting
- Swapping

## Key Learning
This problem demonstrates how three pointers can efficiently sort an array containing three distinct values in a single pass with constant extra space.

**LeetCode Difficulty:** Medium  
**Problem Number:** 75


---

# LeetCode 167 – Two Sum II: Input Array Is Sorted

## Problem Statement
Given a 1-indexed array of integers `numbers` sorted in non-decreasing order and an integer `target`, find two numbers whose sum equals the target.

Return the indices of the two numbers as `[index1, index2]` using 1-based indexing.

## Approach: Two Pointers

### Explanation
The Two Pointers technique efficiently finds the required pair in a sorted array.

1. Initialize `left` to the first index (`0`).
2. Initialize `right` to the last index (`len(numbers) - 1`).
3. Calculate the sum of the elements at both pointers.
4. If the sum equals the target, return their 1-based indices.
5. If the sum is smaller than the target, increment `left`.
6. If the sum is greater than the target, decrement `right`.
7. Continue until the pair is found.

### Python Code

```python
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        left = 0
        right = len(numbers) - 1

        while left < right:

            total = numbers[left] + numbers[right]

            if total == target:
                return [left + 1, right + 1]

            elif total < target:
                left += 1

            else:
                right -= 1

        return []
```

## Example

**Input:**
```python
numbers = [2, 7, 11, 15]
target = 9
```

**Output:**
```python
[1, 2]
```

**Explanation:**

The two numbers are `2` and `7`.

Their sum is `2 + 7 = 9`, which equals the target.

Their 1-based indices are `[1, 2]`.

## Complexity Analysis

- **Time Complexity:** `O(n)` – Each pointer moves through the array at most once.
- **Space Complexity:** `O(1)` – Uses only two pointers and a few variables.

## Concepts Used
- Two Pointers
- Sorted Arrays
- Array Traversal
- Index Manipulation

## Key Learning
A sorted array allows the Two Pointers technique to efficiently find a target pair without using nested loops or additional data structures.

**LeetCode Difficulty:** Medium  
**Problem Number:** 167

---

# LeetCode 1203 – Sort Items by Groups Respecting Dependencies

## Problem
Given `n` items belonging to `m` groups and a list of dependencies (`beforeItems`), arrange all items such that:

1. Items belonging to the same group are placed consecutively.
2. Every item appears after all its prerequisite items.
3. If no valid ordering exists, return an empty list.

Items with group ID `-1` must be assigned unique groups.

## Approach: Topological Sorting (Kahn's Algorithm)

The problem is solved using two separate directed graphs:

### 1. Item Dependency Graph
- Represents dependencies between items belonging to the same group.
- Uses item-level indegree to determine the processing order.

### 2. Group Dependency Graph
- Represents dependencies between different groups.
- Uses group-level indegree to determine the group ordering.

### Algorithm
1. Assign a unique group ID to every ungrouped item (`-1`).
2. Construct the item dependency graph and group dependency graph.
3. Calculate the indegree of every item and group.
4. Apply Kahn's BFS-based topological sorting to the group graph.
5. Apply topological sorting to the item graph.
6. If either graph contains a cycle, return an empty list.
7. Group the sorted items by their group IDs.
8. Combine the items according to the sorted group order.
9. Return the final ordering.

## Python Solution

```python
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1

                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree, size):
            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return result if len(result) == size else []

        sorted_groups = topo_sort(
            group_graph, group_indegree, m
        )

        if not sorted_groups:
            return []

        sorted_items = topo_sort(
            item_graph, item_indegree, n
        )

        if not sorted_items:
            return []

        group_items = defaultdict(list)

        for item in sorted_items:
            group_items[group[item]].append(item)

        result = []

        for g in sorted_groups:
            result.extend(group_items[g])

        return result
```

## Complexity Analysis

Let:
- `N` = Number of items
- `M` = Total number of groups after assigning new groups
- `E` = Number of dependencies

| Complexity | Value |
|---|---|
| Time Complexity | O(N + M + E) |
| Space Complexity | O(N + M + E) |

## Concepts Learned
- Graph Representation
- Directed Acyclic Graph (DAG)
- Topological Sorting
- Kahn's Algorithm
- BFS Traversal
- Indegree Calculation
- Dependency Management
- Cycle Detection
- HashMap and Adjacency Lists

## Key Takeaway
This problem demonstrates how to use **two-level topological sorting** to satisfy both group-level and item-level dependencies while maintaining consecutive group ordering.

**LeetCode Difficulty:** Hard  
**Problem Number:** 1203  
**Language:** Python

---

LeetCode 3884 – First Matching Character From Both Ends

Problem

Given a string "s", find the smallest index "i" such that the character at index "i" matches the character at index "n - i - 1", where "n" is the length of the string.

Return the index if a match exists; otherwise, return "-1".

Approach: Two Pointers

1. Calculate the length of the string using "len(s)".
2. Iterate through the first half of the string.
3. Compare "s[i]" with "s[n - i - 1]".
4. If both characters match, return "i".
5. If no matching characters are found, return "-1".

Python Solution

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)

        for i in range((n + 1) // 2):
            if s[i] == s[n - i - 1]:
                return i

        return -1

Example

Input:

s = "abcacbd"

Output:

1

Explanation:

- Index 0: "a != d"
- Index 1: "b == b"
- Therefore, return "1".

Complexity Analysis

- Time Complexity: O(n) – At most half of the string is traversed.
- Space Complexity: O(1) – Only constant extra space is used.

Key Concepts

- String Manipulation
- Two Pointers
- Indexing
- Character Comparison

Tags

"String" "Two Pointers" "Easy"
