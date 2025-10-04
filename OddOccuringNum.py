'''
Find out the number which does not have a pair in an array/list.
'''

def OddOccuringNum(Arr):
    result = 0
    for num in Arr:
        result ^= num
    return result

Arr = []
size_Arr = int(input("Enter the size of array: "))

while (size_Arr != 0):
    num = int(input("Enter the number for array: "))
    Arr.append(num)
    size_Arr -= 1

result = OddOccuringNum(Arr)
print(result)