import sys
import os
from file_utils import read_file_to_string
from text_data import TextData

if len(sys.argv) < 2:
    print("Usage: python task4_main.py file1 file2 file3 ...")
else:
    for file_path in sys.argv[1:]:
        if os.path.isfile(file_path):
            text = read_file_to_string(file_path)
            name = os.path.basename(file_path)

            data = TextData(name, text)

            print("File:", data.file_name)
            print("Letters:", data.letters)
            print("Vowels:", data.vowels)
            print("Consonants:", data.consonants)
            print("Sentences:", data.sentences)
            print("Longest word:", data.longest_word)
        else:
            print("File not found:", file_path)
