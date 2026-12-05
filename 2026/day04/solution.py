with open('input.txt') as f:
    barcodes = f.read().strip().split('\n')

# PART 1
def comp(instructions: str, barcode_piece: str) -> str:
    new_instruction = ''
    for s1, s2 in zip(instructions, barcode_piece):
        if s1 ==  s2:
            new_instruction += s1
        elif s1 == '?':
            new_instruction += s2
        elif s2 == '?':
            new_instruction += s1
        else:
            return ''
    return new_instruction

def find_instruction(original_barcode):
    for i in range(1,len(original_barcode)):
        barcode = original_barcode
        if rest := len(original_barcode) % i:
            barcode += '?' * (i - rest)
        instruction = barcode[:i]
        for j in range(1, len(barcode) // i):
            instruction = comp(instruction, barcode[i*j:i*(j+1)])
        if instruction:
            return instruction

total = 0
for original_barcode in barcodes:
    instruction = find_instruction(original_barcode)
    if not instruction:
        instruction = original_barcode
        while instruction.startswith('?') and len(instruction) > 1:
            instruction = instruction[-1] + instruction[1:-1]
    total += len(instruction)
print(total)

# PART 2
with open('input.txt') as f:
    original_barcode = f.read().strip().replace('\n','')
print(len(find_instruction(original_barcode)))