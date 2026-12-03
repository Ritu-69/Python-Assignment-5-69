file = open("sample.txt", "r")
print("Is file closed before close()? :", file.closed)

file.close()
print("Is file closed after close()?  :", file.closed)
