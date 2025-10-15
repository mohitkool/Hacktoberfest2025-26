import os
import re

def find_todo_comments(base_dir='.'):
    pattern = re.compile(r'#\s*(TODO|FIXME)', re.IGNORECASE)
    for root, _, files in os.walk(base_dir):
        for f in files:
            if f.endswith('.py'):
                path = os.path.join(root, f)
                with open(path, encoding='utf-8') as file:
                    for i, line in enumerate(file, start=1):
                        if pattern.search(line):
                            print(f"📝 {path}:{i} -> {line.strip()}")

if __name__ == "__main__":
    find_todo_comments()
