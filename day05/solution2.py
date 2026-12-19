from __future__ import annotations

from collections import deque
import re

button_pattern = re.compile(r"\[([^\]]+)\]")
appender_pattern = re.compile(r"([0-9])")
multiplier_pattern = re.compile(r"\*([0-9])")
divider_pattern = re.compile(r"/([0-9])")
replacer_pattern = re.compile(r"([0-9])\->([0-9])")


class AppendButton:

    def __init__(self, value: str):
        self._value = value

    def __repr__(self):
        return f"AppendButton({self._value})"

    def apply(self, value: str):
        return self._value if value == "0" else value + self._value


class MultiplyButton:

    def __init__(self, value: str):
        self._value = int(value)

    def __repr__(self):
        return f"MultiplyButton({self._value})"

    def apply(self, value: str):
        return str(int(value) * self._value)


class DivideButton:

    def __init__(self, value: str):
        self._value = int(value)

    def __repr__(self):
        return f"DivideButton({self._value})"

    def apply(self, value: str):
        return str(int(value) // self._value)


class ReplaceButton:

    def __init__(self, old: str, new: str):
        self._old = old
        self._new = new

    def __repr__(self):
        return f"ReplaceButton({self._old}, {self._new})"

    def apply(self, value: str):
        return value.replace(self._old, self._new)


class OctalConvertButton:

    def __repr__(self):
        return "OctalConvertButton()"

    def apply(self, value: str):
        return f"{int(value):o}"


class BackspaceButton:

    def __repr__(self):
        return "BackspaceButton()"

    def apply(self, value: str):
        return "0" if len(value) == 1 else value[:-1]


def run(lines):
    line = lines[0]
    buttons = parse_buttons(line)
    already_seen = set()
    queue = deque()
    already_seen.add('0')
    queue.append('0')
    while queue:
        screen = queue.pop()
        for b in buttons:
            new_screen = b.apply(screen)
            if len(new_screen) < 5 and not new_screen in already_seen:
                already_seen.add(new_screen)
                queue.append(new_screen)
    return sum([int(x) for x in already_seen])


def parse_buttons(line):
    result = []
    for button_text in button_pattern.findall(line):
        result.append(build_button(button_text))
    return result


def build_button(button_text):
    if m := appender_pattern.fullmatch(button_text):
        return AppendButton(m.group(1))
    elif m := multiplier_pattern.fullmatch(button_text):
        return MultiplyButton(m.group(1))
    elif m := divider_pattern.fullmatch(button_text):
        return DivideButton(m.group(1))
    elif m := replacer_pattern.fullmatch(button_text):
        return ReplaceButton(m.group(1), m.group(2))
    elif button_text == "oct":
        return OctalConvertButton()
    elif button_text == "bksp":
        return BackspaceButton()
    else:
        raise ValueError(f"Invalid button text: {button_text}")
