import os

dir_name = "MyNewFolder"

if not os.path.exists(dir_name):
    os.mkdir(dir_name)
    print(f"Directory '{dir_name}' created successfully.")
else:
    print("Directory already exists.")
