def yes(string):
    check_dict = {')':'(', ']':'[', '}':'{'}
    stack = []
    for char in string:
        if char in check_dict.values():
            stack.append(char)
        elif char in check_dict:
            if stack and check_dict[char] == stack[-1]:
                stack.pop()
            else:
                return False

    return True if len(stack) == 0 else False


print(yes("[[][]]"))
print(yes("][[][{}]]"))
print(yes("[[]{[}]]"))
