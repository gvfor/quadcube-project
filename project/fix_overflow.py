import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace max-width: 320px with width: 100% in mobile btn styles
content = content.replace("max-width: 320px !important;", "max-width: 100% !important;")

# Fix hero title scaling
content = content.replace("clamp(34px, 10vw, 48px)", "clamp(26px, 8vw, 44px)")
content = content.replace("clamp(38px", "clamp(30px")
content = content.replace("clamp(34px", "clamp(26px")
content = content.replace("clamp(32px", "clamp(24px")

# Also add word-break to titles
title_css = ".hero-title-mobile {"
new_title_css = ".hero-title-mobile {\n                word-break: break-word !important;\n                hyphens: auto !important;"
content = content.replace(title_css, new_title_css)

# Update the hero oval size on extra small mobile
content = content.replace("width: 200px !important; height: 280px !important;", "width: 180px !important; height: 260px !important; max-width: 100%;")

# Ensure word wrapping in container globally
content = content.replace("* {\n                box-sizing: border-box !important;\n            }", "* {\n                box-sizing: border-box !important;\n                overflow-wrap: break-word;\n            }")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("Overflow fixed.")
