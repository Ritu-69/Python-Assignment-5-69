import os
import time

filename = "sample.txt"

if os.path.exists(filename):
    stats = os.stat(filename)
    print("File Name:", os.path.basename(filename))
    print("Full Path:", os.path.abspath(filename))
    print("File Size (bytes):", stats.st_size)
    print("Last Modified:", time.ctime(stats.st_mtime))
else:
    print("File not found.")
