def text_to_markdown(text):
    # Convertir les titres
    lines = text.splitlines()
    markdown_lines = []
    
    for line in lines:
        # Titre de niveau 1
        if line.startswith('# '):
            markdown_lines.append(line)
        # Titre de niveau 2
        elif line.startswith('## '):
            markdown_lines.append(line)
        # Liste
        elif line.startswith('- '):
            markdown_lines.append(line)
        # Gras
        elif line.startswith('**') and line.endswith('**'):
            markdown_lines.append(f'**{line[2:-2]}**')
        else:
            markdown_lines.append(line)
    
    return '\n'.join(markdown_lines)

# Exemple d'utilisation
text = """# Titre principal
Ceci est un paragraphe de texte.

## Sous-titre
- Élément de liste 1
- Élément de liste 2

**Texte en gras**
"""

markdown = text_to_markdown(text)
print(markdown)
