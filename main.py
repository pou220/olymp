import sys

data = sys.stdin.read().split()
if not data:
    exit()

K = int(data[0])
raw_words = data[1:]

words = []
for w in raw_words:
    s = w.lower()
    res = ""
    for char in s:
        if 'a' <= char <= 'z' or char == "'":
            res += char
    if res:
        words.append(res)

if not words:
    exit()

unique_words = list(set(words))
unique_set = set(unique_words)

parent = {w: w for w in unique_words}


def find_set(v):
    if v == parent[v]:
        return v
    parent[v] = find_set(parent[v])
    return parent[v]


def union_sets(a, b):
    a = find_set(a)
    b = find_set(b)
    if a != b:
        parent[b] = a


for w1 in unique_words:
    if len(w1) <= 1:
        continue

    if w1 + 'e' in unique_set:
        union_sets(w1, w1 + 'e')
    if w1 + 's' in unique_set:
        union_sets(w1, w1 + 's')

patterns = {}
for w in unique_words:
    if len(w) <= 1:
        continue
    for i in range(len(w)):
        pat = w[:i] + '*' + w[i + 1:]
        if pat not in patterns:
            patterns[pat] = []
        patterns[pat].append(w)

for pat, lst in patterns.items():
    for i in range(1, len(lst)):
        union_sets(lst[0], lst[i])

groups = {}
for w in unique_words:
    root = find_set(w)
    if root not in groups:
        groups[root] = []
    groups[root].append(w)

rep_for_word = {}
for root, members in groups.items():
    rep = min(members)
    for w in members:
        rep_for_word[w] = rep

ans_freq = {}
n = len(words)

for i in range(n):
    w = words[i]
    rep = rep_for_word[w]

    left = max(0, i - K)
    right = min(n - 1, i + K)

    ok = False
    for j in range(left, right + 1):
        if i != j and rep_for_word[words[j]] == rep:
            ok = True
            break

    if ok:
        ans_freq[rep] = ans_freq.get(rep, 0) + 1

res = []
for rep, count in ans_freq.items():
    if count > 0:
        res.append((count, rep))

res.sort(key=lambda x: (-x[0], x[1]))

for count, rep in res:
    print(f"{rep}: {count}")