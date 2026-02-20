import os
import wfdb
import numpy as np
import collections

# Path to the dataset
# Based on the previous successful find, we use the absolute path for safety
data_dir = r"E:\mini project\Jeyasankar-R-Arrythymia-detector-mp1\mitdb\mit-bih-arrhythmia-database-1.0.0\mit-bih-arrhythmia-database-1.0.0"

records = [
    "100", "101", "102", "103", "104", "105", "106", "107", "108", "109",
    "111", "112", "113", "114", "115", "116", "117", "118", "119", "121",
    "122", "123", "124", "200", "201", "202", "203", "205", "207", "208",
    "209", "210", "212", "213", "214", "215", "217", "219", "220", "221",
    "222", "223", "228", "230", "231", "232", "233", "234"
]

SYM_TO_AAMI = {
    "N": "N", "L": "N", "R": "N", "e": "N", "j": "N", "B": "N",
    "A": "S", "a": "S", "J": "S", "S": "S", "n": "S",
    "V": "V", "E": "V", "r": "V", "!": "V",
    "F": "F",
    "/": "Q", "f": "Q", "Q": "Q", "|": "Q", "?": "Q"
}
AAMI_TO_INDEX = {"N": 0, "S": 1, "V": 2, "F": 3, "Q": 4}

global_counts = collections.Counter()

for rec in records:
    try:
        ann = wfdb.rdann(os.path.join(data_dir, rec), 'atr')
        symbols = ann.symbol
        for s in symbols:
            if s in SYM_TO_AAMI:
                aami = SYM_TO_AAMI[s]
                idx = AAMI_TO_INDEX[aami]
                global_counts[idx] += 1
    except Exception as e:
        print(f"Error reading {rec}: {e}")

print("Global Class Counts:")
for i in range(5):
    print(f"Class {i}: {global_counts[i]}")
