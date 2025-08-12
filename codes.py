# print all the prime numbers form 100 to 200
from time import process_time_ns
from types import new_class

# for i in range(100,200):
#     if all(i%j !=0 for j in range(2,i)):
#         print(i)

#sort the elements in a list

# l = [32,4,44355,3.35,56,443,56,3,34,5,6,7,7,4,3,2,66,3,2]
# l.sort(reverse=False)
# print(l)

#sort the list without using the sort function
# new_list=[]
# while l:
#     smaller = l[0]
#     for i in l:
#         if i <= smaller:
#             smaller =i
#     new_list.append(smaller)
#     l.remove(smaller)
#
# print(new_list)

# fibonacci series

# def fibo_list(n):
#     fib = [0, 1]
#     for i in range(2, n):
#         fib.append(fib[i-1] + fib[i-2])
#     return fib
#
# print(fibo_list(6))

# factorial

# def fact(n):
#     num = 1
#     for i in range(1,n+1):
#         num = num *i
#     return num
#
# print(fact(5))

#define class and execute init
# class Test:
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b
#         c = self.a * self.b
#         print(c)
#
# mul = Test(5,3)

#find the missing elements in a list
# l = [1,3,4,5,7,9]
# l.sort()
# for i in range(l[0],max(l)+1):
#     if i not in l:
#         print(i)
