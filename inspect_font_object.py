import UnityPy

file_path = r"C:\Program Files (x86)\Steam\steamapps\common\The Planet Crafter\Planet Crafter_Data\resources.assets"
print(f"Loading {file_path}...")
try:
    env = UnityPy.load(file_path)
    font_objs = [obj for obj in env.objects if obj.type.name == "Font"]
    print(f"Found {len(font_objs)} Font objects:")
    for i, obj in enumerate(font_objs):
        data = obj.read()
        name = getattr(data, "m_Name", "Unnamed")
        print(f"Index {i}: m_Name = '{name}'")
        print("  Attributes of Font:")
        print(dir(data))
        # Let's print some common Font attributes: m_FontData, fontData, font_data
        for field in ["m_FontData", "fontData", "font_data"]:
            if hasattr(data, field):
                val = getattr(data, field)
                print(f"  {field}: type={type(val)}, size={len(val) if val else 0}")
except Exception as e:
    print(f"Error: {e}")
