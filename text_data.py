import re

class TextData:
    def __init__(self, file_name, text):
        self.file_name = file_name
        self.text = text

        self.vowels = 0
        self.consonants = 0
        self.letters = 0
        self.sentences = 0
        self.longest_word = ""

        self.analyze()

    def is_vowel(self, c):
        return c.lower() in "aeiouy"

    def analyze(self):
        for c in self.text:
            if c.isalpha():
                self.letters += 1

                if self.is_vowel(c):
                    self.vowels += 1
                else:
                    self.consonants += 1

        for c in self.text:
            if c in ".!?":
                self.sentences += 1

        words = re.split("[^A-Za-z]+", self.text)
        for w in words:
            if len(w) > len(self.longest_word):
                self.longest_word = w
