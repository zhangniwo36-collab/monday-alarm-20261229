"""
make.fun entry, writes one line to entry.txt
"""

TEXT = "Monday didn't eat my alarm; it just snoozed it, hid it under the pillow, and told my boss I was 'on my way'."

import os

def write_entry():
    content = TEXT
    os.makedirs('output', exist_ok=True)
    try:
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(content)
    except Exception as e:
        print('fallback exception', e)
        with open('output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(content)

if __name__ == "__main__":
    write_entry()
