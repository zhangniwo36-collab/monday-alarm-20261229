import os

def read_entry():
    for path in ['/output/entry.txt', 'output/entry.txt']:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            continue
    raise FileNotFoundError('entry.txt not found')

entry = read_entry()
# Strip trailing newlines for length
content = entry.rstrip('\n')
lines = content.splitlines()
assert len(lines) == 1, f'Expected 1 line, got {len(lines)}'
length = len(lines[0])
assert 1 <= length <= 200, f'Line length {length} out of bounds'
print('Length:', length)
