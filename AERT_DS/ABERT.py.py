 # Name - Riyansh Sharma
 # Roll no. - 2501730447
 # Course - Data Structure in Python 
 # Submited to - Shezad Sir

# Part A: Stack ADT

class StackADT:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        if self.is_empty():
            return "Stack is empty"
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return "Stack is empty"
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


# Part B: Factorial (Recursive)

def factorial(n):
    if n < 0:
        return "Invalid input (n must be >= 0)"
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# Fibonacci (Naive + Memo)


call_count_naive = 0
call_count_memo = 0

def fib_naive(n):
    global call_count_naive
    call_count_naive += 1

    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


def fib_memo(n, memo=None):
    global call_count_memo

    if memo is None:
        memo = {}

    call_count_memo += 1

    if n in memo:
        return memo[n]

    if n <= 1:
        memo[n] = n
    else:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)

    return memo[n]


# Part C: Tower of Hanoi

def hanoi(n, source, auxiliary, destination, stack=None):
    if n == 1:
        move = f"Move disk 1 from {source} to {destination}"
        print(move)
        if stack:
            stack.push(move)
        return

    hanoi(n - 1, source, destination, auxiliary, stack)

    move = f"Move disk {n} from {source} to {destination}"
    print(move)
    if stack:
        stack.push(move)

    hanoi(n - 1, auxiliary, source, destination, stack)


# Part D: Recursive Binary Search

def binary_search(arr, key, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)
    else:
        return binary_search(arr, key, mid + 1, high)


# Main Function 


def main():
    print("===== FACTORIAL TESTS =====")
    for n in [0, 1, 5, 10]:
        print(f"factorial({n}) =", factorial(n))

    print("\n===== FIBONACCI TESTS =====")
    for n in [5, 10, 20, 30]:
        global call_count_naive, call_count_memo

        call_count_naive = 0
        call_count_memo = 0

        result_naive = fib_naive(n)
        naive_calls = call_count_naive

        result_memo = fib_memo(n)
        memo_calls = call_count_memo

        print(f"\nFibonacci({n})")
        print("Naive Result:", result_naive)
        print("Naive Calls:", naive_calls)
        print("Memo Result:", result_memo)
        print("Memo Calls:", memo_calls)

    print("\n===== TOWER OF HANOI (N=3) =====")
    stack = StackADT()
    hanoi(3, "A", "B", "C", stack)

    print("\nTotal Moves Stored in Stack:", stack.size())

    print("\n===== BINARY SEARCH TESTS =====")
    arr = [1,3,5,7,9,11,13]

    for key in [7,1,13,2]:
        result = binary_search(arr, key, 0, len(arr)-1)
        print(f"Search {key} -> Index:", result)

    empty_arr = []
    print("Search in empty array ->", binary_search(empty_arr, 5, 0, len(empty_arr)-1))


if __name__ == "__main__":
    main()