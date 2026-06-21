import os
import shutil
import UnityPy

assets_path = r"C:\Program Files (x86)\Steam\steamapps\common\The Planet Crafter\Planet Crafter_Data\resources.assets"
backup_path = r"C:\Program Files (x86)\Steam\steamapps\common\The Planet Crafter\Planet Crafter_Data\resources.assets.bak"
csv_path = r"c:\dev\The Planet Crafter arabic_translation\Localization.csv"
arial_path = r"C:\Windows\Fonts\arial.ttf"

def repack():
    print("=" * 60)
    print("Repacking Translation and Font into Game Assets")
    print("=" * 60)

    if not os.path.exists(csv_path):
        print(f"[ERROR] Translated CSV file not found at: {csv_path}")
        return

    # Load Arial font if available
    arial_bytes = None
    if os.path.exists(arial_path):
        try:
            with open(arial_path, "rb") as f:
                arial_bytes = list(f.read())
            print(f"[INFO] Loaded Arial font for patching: {len(arial_bytes)} bytes")
        except Exception as e:
            print(f"[WARN] Failed to load Arial font: {e}")
    else:
        print(f"[WARN] Arial font not found at {arial_path}. Arabic text might show as squares.")

    # 1. Create a backup of resources.assets if it doesn't already exist
    if not os.path.exists(backup_path):
        print(f"Creating game asset backup: {backup_path}...")
        try:
            shutil.copyfile(assets_path, backup_path)
            print("[SUCCESS] Backup created successfully.")
        except Exception as e:
            print(f"[ERROR] Failed to create backup: {e}")
            return
    else:
        print("[INFO] Backup file already exists.")

    # 2. Load environment from backup to ensure we repack cleanly
    print(f"Loading assets from: {backup_path}...")
    try:
        env = UnityPy.load(backup_path)
    except Exception as e:
        print(f"[ERROR] Failed to load assets: {e}")
        return

    # 3. Find and replace the TextAsset and Font
    found_localization = False
    found_font = False

    for obj in env.objects:
        # Check for localization text asset
        if obj.type.name == "TextAsset":
            data = obj.read()
            name = getattr(data, "m_Name", "")
            if name.lower() == "localizationspacecrafter":
                print(f"Found localization asset: '{name}'")
                print("Injecting new Arabic translations...")
                
                # Load CSV content as string
                with open(csv_path, "r", encoding="utf-8-sig") as f:
                    csv_str = f.read()
                
                # Replace content
                data.m_Script = csv_str
                data.save()
                found_localization = True
        
        # Check for LiberationSans font asset to patch
        elif obj.type.name == "Font" and arial_bytes:
            data = obj.read()
            name = getattr(data, "m_Name", "")
            if name == "LiberationSans":
                print(f"Found font asset: '{name}'. Patching with Arial...")
                data.m_FontData = arial_bytes
                data.save()
                found_font = True

    if not found_localization:
        print("[ERROR] LocalizationSpaceCrafter asset not found in resources.assets!")
        return

    if not found_font and arial_bytes:
        print("[WARN] LiberationSans font not found or not patched!")

    # 4. Save modified asset bundle back to the game folder
    print(f"Saving repacked assets to: {assets_path}...")
    try:
        saved_bytes = env.file.save()
        with open(assets_path, "wb") as f:
            f.write(saved_bytes)
        print("[SUCCESS] Translations and font successfully repacked and injected into the game!")
    except Exception as e:
        print(f"[ERROR] Failed to save asset file: {e}")

if __name__ == '__main__':
    repack()

