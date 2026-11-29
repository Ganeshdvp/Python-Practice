# 1- Write a Python program to flatten a nested list into a single list using recursion.
Input = [1, [2, 3], [4, [5, 6]], 7]  # [1, 2, 3, 4, 5, 6, 7]
new_list = []
def flatten_list(arr):
    for i in arr:
        if type(i) == list:
            flatten_list(i)
        else:
            new_list.append(i)
flatten_list(Input)
print(new_list)




# 2- Write a Python program to repeatedly calculate the sum of the digits of a number using recursion until a single digit remains.
Input = 9875  # 2
def sum_cal(num):
    if num < 10:
        return num
    total = 0
    while num>0:
        total += (num%10)
        num = num//10

    return sum_cal(total)

print(sum_cal(Input))