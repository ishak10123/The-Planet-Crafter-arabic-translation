import os
import UnityPy

game_data_dir = r"C:\Program Files (x86)\Steam\steamapps\common\The Planet Crafter\Planet Crafter_Data"
print("Scanning all assets files for Font objects...")

for root, dirs, files in os.walk(game_data_dir):
    for file in files:
        if file.endswith('.assets') or file == 'resources.assets' or file.startswith('sharedassets'):
            file_path = os.path.join(root, file)
            try:
                env = UnityPy.load(file_path)
                font_assets = []
                for obj in env.objects:
                    if obj.type.name == "Font":
                        try:
                            data = obj.read()
                            font_assets.append(getattr(data, "m_Name", "Unnamed"))
                        except Exception:
                            pass
                if font_assets:
                    print(f"File: {file_path} -> Fonts: {font_assets}")
            except Exception:
                pass
print("Scan complete.")
