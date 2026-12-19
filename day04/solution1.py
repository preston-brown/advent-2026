from __future__ import annotations

from collections import defaultdict


def run(lines):
    result = 0
    for line in lines:
        result += get_instruction_count(line)
    return result


def get_instruction_count(barcode):
    for size in range(1, len(barcode)):
        p = partition(barcode, size)
        if compare_partition_list(p):
            return size
    return len(barcode)


def partition(barcode, size):
    """
    Partition a barcode into substrings of size `size`.
    Append question marks if the final string's length is less than `size`.
    """
    result = []
    for i in range(0, len(barcode), size):
        result.append(barcode[slice(i, i + size)])
    while len(result[-1]) < size:
        result[-1] += "?"
    return result


def compare_partition_list(partitions):
    """
    Check if all the partitions in the list are equal to each other.
    """
    for i, p1 in enumerate(partitions):
        for j in range(i + 1, len(partitions)):
            if not compare_partitions(p1, partitions[j]):
                return False
    return True


def compare_partitions(p1, p2):
    """
    Compare two partitions.
    They are equal if, for every position i, the i-th character of p1 and p2 are the same character
    or a question mark.
    """
    for i in range(len(p1)):
        if p1[i] != "?" and p2[i] != "?" and p1[i] != p2[i]:
            return False
    return True
