import regex as re

def process_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()

    lines = text.splitlines()


    out_lines = []
    for line in lines:
        new_line = ""
        prev_space = False

        for i in range(len(line)):
            ch = line[i]
            if ch == 'a':
                new_line += 'ا'
                space = False
            elif ch == 's':
                new_line += 'س'
                space = False
            elif ch == 'm':
                new_line += 'م'
                space = False
            elif ch == 't':
                new_line += 'ت'
                space = False
            elif ch == 'h':
                new_line += 'ه'
                space = False
            elif ch == ',':
                new_line += '،'
                space = False
            elif ch == '?':
                new_line += '؟'
                space = False
            elif ch == ' ':
                if not space:  
                    new_line += ' '
                space = True
            else:
                new_line += ch
                space = False

        new_line = new_line.strip()

        if len(new_line) > 0 and new_line[-1] != '.':
            new_line += '.'
        out_lines.append(new_line)

    out_text = "\n".join(out_lines)
    with open(path, "w", encoding="utf-8") as f:
        f.write(out_text)