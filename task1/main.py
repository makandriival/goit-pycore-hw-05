cache = {}

def caching_fibonacci(n):
    # print("cache: ", cache)
    
    def fibonacci(n):
        if n in cache:
            return cache[n]
        if n <= 0:
            return 0
        if n == 1:
            return 1
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]
    
    return fibonacci(n)

# if __name__ == "__main__":
#     print(caching_fibonacci(10))  # Output: 55
#     print(caching_fibonacci(20))  # Output: 6765
#     print(caching_fibonacci(30))  # Output: 832040