import dask.dataframe as dd
import time
import psutil
import os

file_path = "DATA.csv"

process = psutil.Process(os.getpid())

start = time.time()

df = dd.read_csv(file_path)
rows = df.shape[0].compute()

ram_usage = process.memory_info().rss / (1024**2)

end = time.time()

print("Total rows:", rows)
print("Time:", round(end-start,2), "seconds")
print("RAM used:", round(ram_usage,2), "MB")