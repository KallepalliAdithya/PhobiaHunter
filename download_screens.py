import json
import os
import urllib.request
import re
import ssl

# Disable SSL verification
ssl._create_default_https_context = ssl._create_unverified_context

output_file = "/Users/janstevedaniel/.gemini/antigravity/brain/5eb3a807-cf89-4109-9c1e-907d8a5e0c3e/.system_generated/steps/409/output.txt"
dest_dir = "/Users/janstevedaniel/.gemini/antigravity/scratch/Phobiatracker/stitch_screens"

os.makedirs(dest_dir, exist_ok=True)

with open(output_file, "r") as f:
    data = json.load(f)

screens = data.get("screens", [])
print(f"Found {len(screens)} screens.")

for idx, screen in enumerate(screens):
    title = screen.get("title", f"screen_{idx}")
    # sanitize title for filename
    safe_title = re.sub(r'[^\w\s-]', '', title).strip().replace(' ', '_').lower()
    
    html_code = screen.get("htmlCode")
    if not html_code:
        print(f"Skipping {title} (no HTML code).")
        continue
        
    download_url = html_code.get("downloadUrl")
    if not download_url:
        print(f"Skipping {title} (no download URL).")
        continue
        
    file_path = os.path.join(dest_dir, f"{safe_title}.html")
    print(f"Downloading {title} to {file_path}...")
    try:
        urllib.request.urlretrieve(download_url, file_path)
        print(f"Successfully downloaded {title}.")
    except Exception as e:
        print(f"Failed to download {title}: {e}")

print("All downloads finished.")
