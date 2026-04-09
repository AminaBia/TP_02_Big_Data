import os

file_path = "DATA.csv"
compressed_path = "DATAComp.csv.gz"

process = psutil.Process(os.getpid())

start = time.time()

with open(file_path,'rb') as f_in:
    with gzip.open(compressed_path,'wb') as f_out:
        shutil.copyfileobj(f_in,f_out)

ram_usage = process.memory_info().rss / (1024**2)

end = time.time()

print("Time:", round(end-start,2), "seconds")
print("RAM used:", round(ram_usage,2), "MB")
