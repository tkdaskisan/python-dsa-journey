lines = []
while True:
    line = input('Enter lines of sentences:')
    if line == '':
        break
    lines.append(line)

para = (" ".join(lines)).upper()

print(para)