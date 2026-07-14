from pathlib import Path

print("=" * 50)
print("🎬 AI Video Editor Pro v1.0")
print("=" * 50)

folders = [
    "videos",
    "output",
    "assets",
    "assets/fonts",
    "assets/sounds",
    "modules"
]

for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)

print("✅ Project folders are ready!")

print("\nFolders:")
for folder in folders:
    print(f" - {Path(folder).resolve()}")

print("\n🚀 AI Video Editor พร้อมเริ่มทำงาน!")