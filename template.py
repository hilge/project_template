from pathlib import Path
Path("data").mkdir(exist_ok = True)
Path("output").mkdir(exist_ok = True)
Path("readme.md").touch()

print("Your new project folder is now ready..")
