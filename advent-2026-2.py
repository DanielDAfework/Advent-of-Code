from collections import Counter

with open("/Users/daniel/Documents/advent/advent-2026-2-input.txt", "r", encoding="utf-8") as file:
    file_input = file.read().strip()


class LinkedNode:
    def __init__(self, val, next_node=None):
        self.val = val
        self.next = next_node

def part_1(input):
    head =  LinkedNode('r')
    curr = head
    for color in 'oygbv':
        curr.next = LinkedNode(color)
        curr = curr.next
        curr.next = head

    sum = 1
    for i in range(len(input)):
        char = str(input[i])
        while head.next.val != char:
            sum += 1
            head = head.next
        if (i < len(input) - 1) and input[i] == input[i + 1]:
            sum += 1
            head = head.next
    return sum


def part_2(file_input):
    out = ''
    input_freq = Counter(file_input)
    for color in 'rvbgyo':
        for i in range(input_freq[color]):
            out += color
    return part_1(out)
