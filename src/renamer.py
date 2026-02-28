import os
path = input("Шлях до папки: ")
prefix = input("Префікс: ")
files = os.listdir(path)
for i, f in enumerate(files):
    ext = os.path.splitext(f)[1]
    os.rename(os.path.join(path, f), os.path.join(path, f"{prefix}_{i+1}{ext}"))
print("Файли перейменовано!")
