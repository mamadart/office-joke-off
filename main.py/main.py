import pathlib, os
text = pathlib.Path(__file__).with_name("entry.txt").read_text().strip()
os.makedirs("/output", exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(text)
print(text)





