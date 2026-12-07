import re
from collections.abc import Callable
from itertools import product

with open('input.txt') as f:
    buttons = f.read().split()

def compile_button(button: str) -> Callable[[int], int]:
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

compiled_buttons = {compile_button(button) for button in buttons}

def traverse(inputs: {int}, already_found: {int}, n_buttons: int=-1) -> {int}:
    outputs = set()
    for button, input in product(compiled_buttons, inputs):
        output = button(input)
        if output < 1e4 and output not in already_found:
            outputs.add(output)
    if len(outputs) and n_buttons - 1:
        return traverse(outputs, already_found | outputs, n_buttons - 1)
    return already_found | outputs

# PART 1
print(sum(traverse({0}, set(), 3)))

# PART 2
print(sum(traverse({0}, set())))