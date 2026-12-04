from pathlib import Path

print(Path.cwd())
print(Path(__file__))
print(Path(__file__).parent)

folder = Path(__file__).parent
location = folder / "school.json"

print(location)
print(type(location))
print(location.exists())


