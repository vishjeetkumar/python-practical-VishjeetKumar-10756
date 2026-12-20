# Name: vishjeet kumar
# Roll Number: RU-25-10756
# Unit: 2 | Question: 2.2

operations = 0

def fib(n):
    return n if n < 2 else fib(n-1) + fib(n-2)

def fact(n):
    return 1 if n <= 1 else n * fact(n-1)

def total(a):
    return a[0] + total(a[1:]) if a else 0

def search(a, x, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if a[mid] == x:
        return mid
    if x < a[mid]:
        return search(a, x, low, mid-1)
    return search(a, x, mid+1, high)

def discount(price, rate=10):
    result = price * (1-rate/100)  # Local variable
    return result

def count():
    global operations
    operations += 1

while True:
    print('\n1.Fibonacci 2.Factorial 3.List sum 4.Binary search 5.Pipeline 6.Exit')
    ch = input('Choice: ')
    try:
        if ch == '6':
            break
        elif ch in ('1', '2'):
            n = int(input('Enter n: '))
            if not 0 <= n <= (30 if ch == '1' else 500):
                raise ValueError('Number outside supported range')
            print([fib(i) for i in range(n)] if ch == '1' else fact(n))
        elif ch in ('3', '4', '5'):
            a = list(map(int, input('Enter numbers: ').split()))
            if ch == '3':
                print('Sum:', total(a))
            elif ch == '4':
                a.sort()
                print('Sorted list:', a)
                print('Index:', search(a, int(input('Search: ')), 0, len(a)-1))
            else:
                clean = list(filter(lambda x: x >= 0, a))
                evens = list(filter(lambda x: x % 2 == 0, clean))
                print('Cleaned:', clean, '\nEvens:', evens)
                print('Squares:', list(map(lambda x: x*x, evens)))
                print('Discounted:', list(map(lambda x: discount(price=x), clean)))
        else:
            print('Invalid choice')
            continue
        count()
        print('Operations:', operations)
    except (ValueError, RecursionError) as e:
        print('Error:', e)
