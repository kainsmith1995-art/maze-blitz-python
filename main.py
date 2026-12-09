import os


def solve(data):
    p = 0
    t = int(data[p]); p += 1
    answers = []
    for _ in range(t):
        r, c = map(int, data[p].split()); p += 1
        stride = c + 2
        n = (r + 2) * stride
        board = bytearray(b'#') * n
        start = end = 0
        for y in range(1, r + 1):
            row = data[p]; p += 1
            base = y * stride + 1
            board[base:base + c] = row
            x = row.find(b'S')
            if x >= 0:
                start = base + x
            x = row.find(b'E')
            if x >= 0:
                end = base + x
        queue = [start]
        board[start] = 35
        head = 0
        depth = 0
        found = False
        while head < len(queue) and not found:
            stop = len(queue)
            depth += 1
            while head < stop:
                pos = queue[head]; head += 1
                for q in (pos - stride, pos + stride, pos - 1, pos + 1):
                    if board[q] != 35:
                        if q == end:
                            answers.append(str(depth))
                            found = True
                            break
                        board[q] = 35
                        queue.append(q)
                if found:
                    break
        if not found:
            answers.append('-1')
    return answers


def main():
    input_dir = '/input' if os.path.isdir('/input') else os.path.join(os.getcwd(), 'input')
    output_dir = '/output' if os.path.isdir('/output') else os.path.join(os.getcwd(), 'output')
    inputs = os.listdir(input_dir)
    if not inputs:
        return
    name = inputs[0]
    with open(input_dir + '/' + name, 'rb') as f:
        data = f.read().splitlines()
    answers = solve(data)
    os.makedirs(output_dir, exist_ok=True)
    with open(output_dir + '/' + name.rsplit('.', 1)[0] + '.out', 'w') as f:
        f.write('\n'.join(answers))


if __name__ == '__main__':
    main()
