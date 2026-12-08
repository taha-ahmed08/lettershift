"""Deterministic four-letter word ladders, using breadth-first search."""
from collections import deque
from datetime import date
from pathlib import Path
import random
import re
import hashlib

DATA = Path(__file__).parent / 'data' / 'words.txt'
WORDS = {}
for line in DATA.read_text().splitlines():
    word, count = line.split()
    WORDS[word] = int(count)
COMMON = sorted(w for w in WORDS if WORDS[w] >= 20)
GRAPH = {w: tuple(sorted(w[:i]+c+w[i+1:] for i in range(4) for c in 'abcdefghijklmnopqrstuvwxyz' if c != w[i] and w[:i]+c+w[i+1:] in WORDS)) for w in WORDS}

def shortest_path(start, target):
    if start not in GRAPH or target not in GRAPH:
        return None
    parents = {start: None}
    queue = deque([start])
    while queue:
        word = queue.popleft()
        if word == target:
            path = []
            while word is not None:
                path.append(word)
                word = parents[word]
            return path[::-1]
        for nxt in GRAPH[word]:
            if nxt not in parents:
                parents[nxt] = word
                queue.append(nxt)
    return None

def valid_move(current, word):
    return word in WORDS and len(current) == 4 and sum(a != b for a,b in zip(current,word)) == 1

def puzzle(seed, mode):
    rng = random.Random(int(hashlib.sha256(('lettershift-v1:'+seed).encode()).hexdigest(),16))
    starts = COMMON.copy(); rng.shuffle(starts)
    for start in starts:
        distances = {start: 0}; q = deque([start])
        while q:
            w = q.popleft()
            if distances[w] == 6: continue
            for n in GRAPH[w]:
                if n not in distances:
                    distances[n] = distances[w]+1; q.append(n)
        options = sorted(w for w,d in distances.items() if 4 <= d <= 6 and WORDS[w]>=20)
        if options:
            target = rng.choice(options)
            return {'id': mode+':'+seed, 'mode':mode,'start':start,'target':target,'optimal':distances[target]}
    raise RuntimeError('No suitable puzzle in dictionary')
