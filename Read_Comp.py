import pandas as pd
import time
import psutil
import os

compressed_path = "DATAComp.csv.gz"

process = psutil.Process(os.getpid())

start = time.time()

rows = 0
for chunk in pd.read_csv(compressed_path, chunksize=100000, compression="gzip"):
    rows += len(chunk)

ram_usage = process.memory_info().rss / (1024**2)

end = time.time()

print("Total rows:", rows)
print("Time:", round(end-start,2), "seconds")
print("RAM used:", round(ram_usage,2), "MB")