import os
import collections
import itertools
import re
import shutil

folder = "./series"
new_folder = './sorted_series'

files = [os.path.splitext(f)[0] for f in os.listdir(folder) if f.endswith(".csv")]


def tokenize(name):
    # split by space, underscore, or hyphen
    return re.split(r'[\s,_-]+', name)


def common_word_prefix(a, b):
    a_words, b_words = tokenize(a), tokenize(b)
    prefix = []
    for aw, bw in zip(a_words, b_words):
        if aw == bw:
            prefix.append(aw)
        else:
            break
    return " ".join(prefix)


# count word-based prefixes
prefix_counts = collections.Counter()
for f1, f2 in itertools.combinations(files, 2):
    prefix = common_word_prefix(f1, f2)
    if prefix and len(prefix.split()) >= 2:  # ignore single-word matches
        prefix_counts[prefix] += 1

# choose top N most common prefixes
top_prefixes = [p for p, _ in prefix_counts.most_common(25)]

# group by those prefixes
groups = {p: [] for p in top_prefixes}
ungrouped = []

for f in files:
    matched = False
    for p in top_prefixes:
        if f.startswith(p.replace(" ", "_")) or f.startswith(p + " "):
            groups[p].append(f)
            matched = True
            break
    if not matched:
        ungrouped.append(f)

# display
for prefix, fs in groups.items():
    if not fs:
        continue
    dest_folder = os.path.join(new_folder, prefix)
    os.makedirs(dest_folder, exist_ok=True)

    print(f"\nGroup '{prefix}':")
    for f in fs:
        src = os.path.join(folder, f + ".csv")
        dst = os.path.join(dest_folder, f + ".csv")
        shutil.copy(src, dst)
        print("  moved:", f + ".csv")

if ungrouped:
    print("\nUncategorized:")
    for f in ungrouped:
        print("  ", f + ".csv")
