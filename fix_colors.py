import glob, os
dirs = [
    r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\templates\users',
    r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\assistant\templates\assistant',
    r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\circuits\templates\circuits',
    r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\simulator\templates\simulator',
    r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\learning\templates\learning'
]
for d in dirs:
    for f in glob.glob(os.path.join(d, '*.html')):
        with open(f, 'r', encoding='utf-8') as file:
            content = file.read()
            if 'text-light' in content:
                content = content.replace('text-light', 'text-dark')
                with open(f, 'w', encoding='utf-8') as out:
                    out.write(content)
                print(f'Updated {os.path.basename(f)}')
