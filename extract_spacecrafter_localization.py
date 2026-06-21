import os
import UnityPy

file_path = r"C:\Program Files (x86)\Steam\steamapps\common\The Planet Crafter\Planet Crafter_Data\resources.assets"
output_path = r"c:\dev\The Planet Crafter arabic_translation\Localization.csv"

print(f"Loading {file_path}...")
try:
    env = UnityPy.load(file_path)
    found = False
    for obj in env.objects:
        if obj.type.name == "TextAsset":
            data = obj.read()
            name = getattr(data, "m_Name", "")
            if name.lower() == "localizationspacecrafter":
                print(f"Found localization asset: {name}")
                script_content = getattr(data, "m_Script", None)
                if script_content is not None:
                    # Let's check type
                    if isinstance(script_content, str):
                        with open(output_path, "w", encoding="utf-8-sig") as f:
                            f.write(script_content)
                    else:
                        with open(output_path, "wb") as f:
                            f.write(script_content)
                    print(f"Successfully wrote {len(script_content)} bytes/characters to {output_path}")
                    found = True
                    break
    if not found:
        print("LocalizationSpaceCrafter not found in assets!")
except Exception as e:
    print(f"Error: {e}")
