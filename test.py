#To find the missing elements of a list of given range
# lst1 = [7,6,1,5,3,2]
#output = [4]
from itertools import count
from turtledemo.chaos import coosys


# lst2 = [45,42,47,40,46]
# output = [41,43,44]

# lst2.sort()
# print(lst2)
# all_items = []
# length = len(lst2)
# for i in range(lst2[0], lst2[-1]):
#     all_items.append(i)
#
# print(all_items)
#
# for i in all_items:
#     if i not in lst2:
#         print(i)

#----------------------------------------------

#find the count of dict keys which is containing the list values
# my_dict = {
#     "name": ["Alice", "Bob"],
#     "age": [25, 30],
#     "city": "New York"
# }
#
# count = 0
#
# for i in my_dict:
#     if type(my_dict[i]) == list:
#         count+=1
#         # print(i)
# print(count)

#-----------------------------------

#find the duplicate elements of a list which has multiple data types

# list= ['a',1,2,3,5,3,2,3,5,3,2,True,4.6]
# dup = []
# for i in list:
#     if list.count(i)>1 and i not in dup :
#         dup.append(i)
#
# print(dup)

#second method:
# for i in range(len(list)):
#     for j in range(i+1, len(list)):
#         if list[i]==list[j] and list[j] not in dup:
#             dup.append(list[j])
#
# print(dup)

#---------------------------------------

#find the vowels present in given string from user

# name = input('Enter a name:')
# vowels = ['a','e','i','o','u']
# count = 0
# for n in name:
#     if n in vowels:
#         count +=1
# print(count)

# here if we are not defining the vowels in list then also inside the for loop we can check the vowels with "or" operator

#----------------------------------------

# write a program to display the words that are repeated more than or equal to N times in the text
#Two inputs are provided by the user where 1st is the words separated by space and 2nd is the number of repeatation to be checked

# words = input("give the words: ").split()
# num = int(input("provide number: "))
# dict = {}
# # print(words)
# for word in words:
#     if word in dict:
#         dict[word] += 1
#     else:
#         dict[word] = 1
#
# # print(dict)
#
# for key in dict:
#     if dict[key] >= num:
#         print(key, end=' ')

# if here we want ot print NA if no words repeats then in the last for loop instead of printing the key we can append to a list and check the length for NA

#----------------------------------------------

# print the set of pair whose product is maximum among all the items

# arr = [5,3,1,4,3,7,6,9,2]
# arr = [0,-2,-1,-4,5,-8,7,-8,8]
# maxval = 0
# final = []
# for i in range(len(arr)):
#     for j in range(i+1, len(arr)):
#         product = arr[i]*arr[j]
#         if product > maxval:
#             maxval = product
#             values = f"{arr[i]} {arr[j]}"
#             final.clear()
#             final.append(values)
#
# final = tuple(final)
# print(final)

#------------------------------------------------------
#find the maximum pair of stick from the given array to form a rectangle

# def rectangle(num, arr):
#     n_arr = []
#     for i in arr:
#         if arr.count(i) >= 2 and i not in n_arr:
#             n_arr.append(i)
#
#     maxval = 0
#     for i in range(len(n_arr)):
#         for j in range(i+1, len(n_arr)):
#             if n_arr[i]*n_arr[j] > maxval:
#                 maxval = n_arr[i]*n_arr[j]
#     return maxval
#
# print(rectangle(5,[1,8,1,8,8]))

#-------------------------------------------------------
#remove one element each time and check for the rest of the string if it is matching with an given array.
# def equilization(n,m,s,t):
#     counter = 0
#     newlist = list(s)
#
#     for i in range(n):
#         char = newlist.pop(i)
#         for ele in range(len(t)):
#             if "".join(newlist) == t[ele]:
#                 counter+=1
#         newlist.insert(i,char)
#     return counter
#
#
# print(equilization(5,4,'abcde',['abcd','abcc','cddd','acde']))

#--------------------------------------------------------------------------

# class Solution:
#     def findUnion(self, a, b):
#         counter={}
#         for i in a:
#             if i not in counter:
#                 counter[i] = 1
#             else:
#                 counter[i] += 1
#         print(counter)
#         for i in b:
#             if i not in counter:
#                 counter[i] = 1
#             else:
#                 counter[i] += 1
#         print(counter)
#         l=[]
#         for i in counter:
#             if counter[i] >= 1:
#                 l.append(i)
#
#         return sorted(l)
#
# obj = Solution()
# print(obj.findUnion([1, 2, 3], [4, 5, 6]))

#Move all 1s to left and all zeros to right in resultant list

# l = [1,0,1,1,0,1,0]
# result = []
# result0 = []
# for i in l:
#     if i == 1:
#         result.append(i)
#     else:
#         result0.append(i)
#
# print(result+result0)








s = "banana"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch,0) + 1
print(freq)

























