import re
from pathlib import Path

# Paths to modify
root_dir = Path("/Users/janstevedaniel/.gemini/antigravity/scratch/Phobiatracker")
index_path = root_dir / "index.html"
schema_path = root_dir / "schema.sql"
py_path_1 = root_dir / "Phobia" / "Phobia" / "main.py"
py_path_2 = root_dir / "Phobia" / "main.py"

def replace_in_file(path, replacements):
    if not path.exists():
        print(f"Skipping {path} (not found)")
        return
    
    content = path.read_text(encoding="utf-8")
    original = content
    
    for old, new in replacements:
        content = content.replace(old, new)
        
    if content != original:
        path.write_text(content, encoding="utf-8")
        print(f"Successfully updated {path}")
    else:
        print(f"No changes made to {path}")

# Replacement pairs for HTML
html_replacements = [
    ("PhobiaGram — Mental Wellness Sanctuary", "Phobia Analyzer — Mental Wellness Sanctuary"),
    ("New PhobiaGram Design", "New Phobia Analyzer Design"),
    ("P H O B I A G R A M", "P H O B I A   A N A L Y Z E R"),
    ("PhobiaGram helps you explore", "Phobia Analyzer helps you explore"),
    ("text-on-surface\">PHOBIAGRAM</span>", "text-on-surface\">PHOBIA ANALYZER</span>"),
    ("text-on-surface\">PHOBIAGRAM</span>", "text-on-surface\">PHOBIA ANALYZER</span>"),
    ("text-on-surface font-semibold text-2xl tracking-[0.25em]\">PHOBIAGRAM", "text-on-surface font-semibold text-2xl tracking-[0.25em]\">PHOBIA ANALYZER"),
    # Case when PHOBIAGRAM is matched literally
    ("PHOBIAGRAM</span>", "PHOBIA ANALYZER</span>"),
    ("@phobiagram.com", "@phobiaanalyzer.com"),
    ("phobiagram_v2_reset_active", "phobiaanalyzer_v2_reset_active"),
    ("part of the PhobiaGram platform.", "part of the Phobia Analyzer platform."),
    ("You are PhobiaGram's compassionate", "You are Phobia Analyzer's compassionate"),
    ("PHOBIAGRAM - AI ASSISTANT CHAT TRANSCRIPT", "PHOBIA ANALYZER - AI ASSISTANT CHAT TRANSCRIPT"),
    ("PHOBIAGRAM REPORT", "PHOBIA ANALYZER REPORT"),
    ("— PhobiaGram", "— Phobia Analyzer")
]

# Replacement pairs for SQL
sql_replacements = [
    ("PhobiaGram — Cloud", "Phobia Analyzer — Cloud")
]

# Replacement pairs for Python files
py_replacements = [
    ('text="PhobiaGram"', 'text="Phobia Analyzer"')
]

# Execute replacements
replace_in_file(index_path, html_replacements)
replace_in_file(schema_path, sql_replacements)
replace_in_file(py_path_1, py_replacements)
replace_in_file(py_path_2, py_replacements)

print("Renaming check complete.")
