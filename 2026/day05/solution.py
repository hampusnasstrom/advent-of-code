import re
from itertools import chain, product

with open('input.txt') as f:
    buttons = f.read().split()

def compile_button(button: str):
    if button == '[bksp]':
        return lambda input: int(str(input)[:-1] or 0)
    elif button == '[oct]':
        return lambda input: int(oct(input)[2:])
    elif match := re.search(r'^\[(\d+)->(\d+)\]$',button):
        return lambda input: int(str(input).replace(match.group(1), match.group(2)))
    elif match := re.search(r'^\[(\d+)\]$',button):
        return lambda input: int(str(input or '') + match.group(1))
    elif match := re.search(r'^\[\*(\d+)\]$',button):
        return lambda input: input * int(match.group(1))
    elif match := re.search(r'^\[\/(\d+)\]$',button):
        return lambda input: input // int(match.group(1))
    else:
        raise ValueError(f'Button {button} of unknown type')

def apply(buttons, input=0):
    output = buttons[0](input)
    if output > 9999:
        return input 
    if len(buttons) > 1:
        return apply(buttons[1:], output)
    else:
        return output

compiled = {compile_button(button) for button in buttons}

# test_buttons = '[9] [*9] [/2] [1->9] [oct] [bksp]'.split()
# compiled_test_buttons = {compile_button(button) for button in test_buttons}

# PART 1
print(sum({apply(ps) for ps in chain(*[product(compiled, repeat=i+1) for i in range(3)])}))
