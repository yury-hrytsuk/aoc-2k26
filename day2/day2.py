import pathlib

og_path = pathlib.Path('input.txt').read_text().strip()
index = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

def travel(path):
    i = 0
    traveled = 6 if path[0] == "r" else index[path[0]]
    while i < len(path) - 1:
        current_char = path[i]
        next_char = path[i+1]
        if index[next_char] > index[current_char]:
            hop = index[next_char] - index[current_char]
        elif index[current_char] == index[next_char]:
            hop = 6
        else:
            delta = index[current_char] - index[next_char]
            hop = 6 - delta
        traveled += hop
        i += 1

    return traveled

print("og -->", travel(og_path))

# pt. 2
rearranged = sorted(og_path, key=lambda x: index[x] if x != "r" else 6, reverse=True)
rearranged_path = "".join(rearranged)

print("rearranged -->", travel(rearranged_path))
