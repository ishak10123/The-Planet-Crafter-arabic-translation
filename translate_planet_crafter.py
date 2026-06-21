import os
import sys
import re
import urllib.request
import urllib.parse
import json
import time
import arabic_reshaper
from bidi.algorithm import get_display

# Initialize Arabic Reshaper (Factorio/Brotato-compatible TrueType font shaping)
reshaper = arabic_reshaper.ArabicReshaper(
    arabic_reshaper.config_for_true_type_font(
        "C:\\Windows\\Fonts\\arial.ttf",
        arabic_reshaper.ENABLE_ALL_LIGATURES
    )
)

# Translation Cache Paths
brotato_cache_path = r"C:\dev\Brotato arabic_translation\brotato_translation_cache.json"
local_cache_path = r"c:\dev\The Planet Crafter arabic_translation\planet_crafter_translation_cache.json"
csv_path = r"c:\dev\The Planet Crafter arabic_translation\Localization.csv"

cache = {}

def load_cache():
    global cache
    # First load Brotato cache (old project) to save API calls
    if os.path.exists(brotato_cache_path):
        try:
            with open(brotato_cache_path, "r", encoding="utf-8") as f:
                brotato_cache = json.load(f)
            cache.update(brotato_cache)
            print(f"[CACHE] Loaded {len(brotato_cache)} translations from Brotato cache.")
        except Exception as e:
            print(f"[CACHE WARN] Could not load Brotato cache: {e}")
            
    # Then load local Planet Crafter cache (overrides/adds new keys)
    if os.path.exists(local_cache_path):
        try:
            with open(local_cache_path, "r", encoding="utf-8") as f:
                local_cache = json.load(f)
            cache.update(local_cache)
            print(f"[CACHE] Loaded {len(local_cache)} translations from local cache.")
        except Exception as e:
            print(f"[CACHE WARN] Could not load local cache: {e}")
            
    print(f"[CACHE] Total cached translations: {len(cache)}")

def save_cache():
    # Only save the local cache differences to local_cache_path to keep it clean,
    # or save the entire combined cache. Let's save the combined cache locally.
    temp_path = local_cache_path + ".tmp"
    try:
        with open(temp_path, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=4)
        if os.path.exists(temp_path):
            os.replace(temp_path, local_cache_path)
    except Exception as e:
        print(f"[CACHE ERROR] Failed to save cache: {e}")

def contains_arabic(text):
    return bool(re.search(r'[\u0600-\u06FF]', text))

def translate_text(text, from_lang='en', to_lang='ar'):
    stripped = text.strip()
    if not stripped:
        return text
    
    # Check cache first
    if stripped in cache:
        return cache[stripped]
    
    # If the text has no alphabetical characters, don't translate
    if not re.search(r'[a-zA-Z]', stripped):
        cache[stripped] = stripped
        return stripped

    url = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=" + from_lang + "&tl=" + to_lang + "&dt=t&q=" + urllib.parse.quote(stripped)
    
    max_retries = 3
    sleep_time = 2.0
    for attempt in range(1, max_retries + 1):
        try:
            req = urllib.request.Request(
                url, 
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            )
            with urllib.request.urlopen(req, timeout=10) as response:
                data = json.loads(response.read().decode('utf-8'))
                translated = "".join([segment[0] for segment in data[0] if segment[0]])
                
                # Replace asterisk in translation to avoid breaking CSV
                translated = translated.replace('*', ' ')
                
                # Save to cache
                cache[stripped] = translated
                return translated
        except Exception as e:
            print(f"\n[WARN] Translation attempt {attempt}/{max_retries} failed: {e}")
            if attempt < max_retries:
                time.sleep(sleep_time)
                sleep_time *= 2
            else:
                return None

def process_value(value):
    if not value or not value.strip():
        return value
        
    if contains_arabic(value):
        return value

    # Unity Rich Text and curly brace tags regex
    tag_regex = re.compile(r'(\{[a-zA-Z0-9_]+\}|<[^>]+>|\\n)')
    
    parts = tag_regex.split(value)
    original_tags = {}
    placeholders_parts = []
    
    placeholder_count = 0
    for part in parts:
        if tag_regex.match(part):
            placeholder = f"XYZT_{placeholder_count}"
            original_tags[placeholder_count] = part
            placeholders_parts.append(placeholder)
            placeholder_count += 1
        else:
            placeholders_parts.append(part)
            
    text_to_translate = "".join(placeholders_parts)
    
    translated_text = translate_text(text_to_translate)
    if not translated_text:
        return value # Fallback
        
    # Restore placeholders
    translated_text = re.sub(r'[xX][yY][zZ][tT]\s*_\s*(\d+)', r'XYZT_\1', translated_text)
    for placeholder_idx, original_tag in original_tags.items():
        translated_text = translated_text.replace(f"XYZT_{placeholder_idx}", original_tag)
        
    # Shape and apply BiDi
    if contains_arabic(translated_text):
        # Handle line breaks correctly
        lines = translated_text.split('\\n')
        processed_lines = []
        for line in lines:
            if contains_arabic(line):
                reshaped = reshaper.reshape(line)
                processed_lines.append(get_display(reshaped, base_dir='R'))
            else:
                processed_lines.append(line)
        return '\\n'.join(processed_lines)
    else:
        return translated_text

def translate_csv(dry_run=False, limit=5):
    print(f"\n[PROCESSING] Translating {csv_path}...")
    if not os.path.exists(csv_path):
        print(f"[ERROR] File '{csv_path}' not found!")
        return
        
    with open(csv_path, "r", encoding="utf-8-sig") as f:
        content = f.read()
        
    lines = content.split('\n')
    new_lines = []
    
    translated_count = 0
    total_lines = len(lines)
    
    for idx, line in enumerate(lines):
        trimmed = line.strip()
        if not trimmed:
            new_lines.append(line)
            continue
            
        columns = trimmed.split('*')
        
        # Check if this is the header row
        if idx == 0:
            # We want columns[13] = "turk" (index 13)
            if len(columns) > 13:
                columns[13] = "turk"
            new_lines.append("*".join(columns))
            continue
            
        # Check if this is the LANGUAGE row
        if len(columns) > 13 and columns[0] == "LANGUAGE":
            # Arabic name reshaped and reversed: "العربية"
            arabic_name = get_display(reshaper.reshape("العربية"))
            columns[13] = arabic_name
            new_lines.append("*".join(columns))
            continue
            
        if len(columns) <= 13:
            # Not enough columns, write line as is
            new_lines.append(line)
            continue
            
        key = columns[0]
        en_val = columns[2]
        tr_val = columns[13]
        
        if dry_run and translated_count >= limit:
            new_lines.append(line)
            continue
            
        # Translate if Turkish value does not already contain Arabic
        if not contains_arabic(tr_val):
            print(f"\rTranslating line {idx}/{total_lines}...", end="", flush=True)
            translated_val = process_value(en_val)
            columns[13] = translated_val
            translated_count += 1
            
            if translated_count % 10 == 0:
                save_cache()
                
        new_lines.append("*".join(columns))
        
    print(f"\n[DONE] Processed file. Translated {translated_count} new entries.")
    save_cache()
    
    # Save back to CSV
    temp_path = csv_path + ".tmp"
    with open(temp_path, "w", encoding="utf-8-sig", newline="") as f:
        # Write exactly using the \n line break format the game expects
        f.write("\n".join(new_lines))
        
    if os.path.exists(temp_path):
        os.replace(temp_path, csv_path)
    print(f"[SUCCESS] Updated {csv_path}")

def main():
    if sys.platform.startswith('win'):
        import codecs
        try:
            sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'replace')
            sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'replace')
        except AttributeError:
            pass

    print("=" * 60)
    print("The Planet Crafter Arabic Translation Automation Tool")
    print("=" * 60)
    
    load_cache()
    
    while True:
        print("\nSelect Mode:")
        print("1. Dry-Run (Translate first 5 rows of Localization.csv)")
        print("2. Translate Localization.csv (Full Run)")
        print("3. Exit")
        
        try:
            choice = input("\nEnter choice (1-3): ").strip()
        except KeyboardInterrupt:
            print("\nExiting.")
            break
            
        if choice == '1':
            translate_csv(dry_run=True, limit=5)
        elif choice == '2':
            translate_csv(dry_run=False)
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == '__main__':
    main()
