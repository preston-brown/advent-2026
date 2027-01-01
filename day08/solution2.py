from __future__ import annotations

import math


class StringGenerator:

    def __init__(self, seed):
        self._seed = seed

    def get_character(self, i):
        """
        Returns the ith character of a string generated according to the rules of problem 8.
        Callers are indexing as if the 0th character was the first character of the seed. 
        But our algorithm works better if we adjust the 0th character to be the first character
        immediately after the seed. 
        """
        assert i >= 0
        return self._get_character(i - len(self._seed))

    def _get_character(self, i):
        """
        The initial characters in the string are provided by a seed. 
        The other characters are provided by copying and reversing existing portions of the string. 
        So given an index i we can calculate its value by calculating the value of index j it was copied from.
        If we do this recursively eventually we'll end up with an index directly into the seed itself, which will provide us
        with an actual character value. 

        We think of the generated string as consisting of a the provided seed followed by some number of segments. 
        Segment 1 is one character long and comes immediately after the seed. 
        Segment 2 is two characters long and comes immediately after segment 1. Etc. 
        """
        if i < 0:
            return self._seed[i]
        segment = math.floor(math.sqrt(2 * i + 1) + 0.5)
        offset_within_segment = ((segment - 1) * segment // 2) - i
        ancestor_of_first_cell_in_segment = (2 * segment) - len(self._seed) - 2
        j = ancestor_of_first_cell_in_segment + offset_within_segment
        return self._get_character(j)


def run(lines):
    seed, start, length = parse_input(lines)
    start = start + 100000000000000 - 1
    foo = StringGenerator(seed)
    characters = [foo.get_character(i) for i in range(start, start + length)]
    return "".join(characters)


def parse_input(lines):
    seed, start, length = None, None, None
    for i, line in enumerate(lines):
        if i == 0:
            seed = line.split(": ")[1]
        elif i == 1:
            start = int(line.split(": ")[1])
        elif i == 2:
            length = int(line.split(": ")[1])
        else:
            raise ValueError(f"More lines than expected")
    return seed, start, length
