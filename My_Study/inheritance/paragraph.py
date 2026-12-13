from abc import ABC, abstractmethod


class Paragraph(ABC):
    def __init__(self, length):
        self.length = length
        self._lines = []
        self._current_line = ""

    def add(self, text):
        for word in text.split():
            if not self._current_line:
                self._current_line = word
            elif len(self._current_line) + 1 + len(word) <= self.length:
                self._current_line += " " + word
            else:
                self._lines.append(self._current_line)
                self._current_line = word

    def _flush(self):
        if self._current_line:
            self._lines.append(self._current_line)
        lines_to_print = self._lines
        self._lines = []
        self._current_line = ""
        return lines_to_print

    @abstractmethod
    def end(self):
        pass


class LeftParagraph(Paragraph):
    def end(self):
        for line in self._flush():
            print(line)


class RightParagraph(Paragraph):
    def end(self):
        for line in self._flush():
            print(line.rjust(self.length))


leftparagraph = LeftParagraph(10)

leftparagraph.add('death')
leftparagraph.add('can have me')
leftparagraph.add('when it earns me')

print(leftparagraph.iterable)
