def countdown(n):
    while n > 0:
        yield n
        n -= 1
g = countdown(3)
 
print(next(g))  # prints 3

sq_gen = (x*x for x in range(5))

print(next(sq_gen))     # 0
print(list(sq_gen))     # [1, 4, 9, 16] (remaining)
