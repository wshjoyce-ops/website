import os
import re

directory = r"d:\Personal\Desktop\website"

def clean_file(filepath):
    try:
        if not os.path.isfile(filepath):
            return
            
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        # Find the <style> block
        # Using a more robust regex for style tags
        style_match = re.search(r'<style>.*?</style>', content, re.DOTALL)
        if not style_match:
            return

        style_content = style_match.group(0)
        
        # Extract unique color/filter if they exist
        filter_match = re.search(r'filter:\s*(drop-shadow\([^)]+\));', style_content)
        accent_match = re.search(r'color:\s*(#[0-9a-fA-F]{3,6}|[a-zA-Z]+);', style_content)
        # Note: Some files use var(--accent-color) or define it in a specific class.
        
        # Let's try to extract any hex color or filter.
        unique_filter = filter_match.group(1) if filter_match else ""
        unique_accent = accent_match.group(1) if accent_match else ""
        
        # If no accent found, check for the badge icon color specifically
        if not unique_accent:
            badge_match = re.search(r'\.attr-badge i\s*\{[^}]*?color:\s*(#[0-9a-fA-F]{3,6}|[a-zA-Z]+);', style_content)
            unique_accent = badge_match.group(1) if badge_match else ""

        # New clean style block
        new_style = "\n"
        if unique_accent:
            new_style += f"        :root {{ --accent-color: {unique_accent}; }}\n"
        if unique_filter:
            new_style += f"        .char-visual img {{ filter: {unique_filter}; }}\n"
        new_style += "    "
        
        new_content = content.replace(style_match.group(0), f"<style>{new_style}</style>")
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Cleaned {filepath}")
        
    except Exception as e:
        print(f"Error cleaning {filepath}: {e}")

def main():
    # Only clean character-specific pages, skip major layout pages
    skip = ["index.html", "characters.html", "styles.css"]
    files = [f for f in os.listdir(directory) if f.endswith(".html") and f not in skip]
    
    for f in files:
        filepath = os.path.join(directory, f)
        clean_file(filepath)

if __name__ == "__main__":
    main()
