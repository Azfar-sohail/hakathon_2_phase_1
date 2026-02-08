#!/usr/bin/env python3
"""Quick script to fix test file Unicode issues."""

with open('tests/unit/test_models.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace all the Unicode emoji with simple text markers
replacements = [
    ('✅', '[PASS]'),
    ('🎉', '[SUCCESS]'),
]

for old, new in replacements:
    content = content.replace(old, new)

with open('tests/unit/test_models.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed test file Unicode issues")