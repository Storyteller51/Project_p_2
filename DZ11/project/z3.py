import os
directory = "project"
entries = os.listdir(directory)

txt_files = [
    name for name in entries
    if name.endswith(".txt") and os.path.isfile(os.path.join(directory, name))
]

print("Файлы с расширением .txt:")
for name in txt_files:
    print(f"  - {name}")

print(f"Количество: {len(txt_files)}")