# 1- write a python program to remove all spaces from a string using recursion.
Input = "hello world python"  # helloworldpython
def remove_spaces(s,index):
    if len(s)-1 == index:
        if s[index] != ' ': 
            return s[index]
        else:
            return ''
    if s[index] == ' ':
        return remove_spaces(s,index+1)
    else:
        return s[index] + remove_spaces(s,index+1)
    
print(remove_spaces(Input,0))



# 2- Given a string and a character, count how many times the character appears using recursion.
Input = "programming"
search = 'g' # 2
def count_ch(s,search,index):
    if len(s)-1 < index:
        return 0
    if s[index] == search:
        return 1 + count_ch(s,search,index+1)
    
    return count_ch(s,search,index+1)

print(count_ch(Input,search,0))



# 3- Count the number of zeros in a given integer using recursion. 
Input = 1002005   # 4
def count_zeros(num):
    digit = num%10
    if num < 10:
        if digit == 0:
            return digit
        else:
            return 0
    if digit == 0:
        return 1 + count_zeros(num//10)
    else:
        return count_zeros(num//10)
print(count_zeros(Input))