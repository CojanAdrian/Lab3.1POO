def read_file_to_string(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
