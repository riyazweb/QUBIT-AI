import os
import glob

dirs_to_check = [
    r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\templates\users',
    r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\assistant\templates\assistant',
    r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\circuits\templates\circuits',
    r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\simulator\templates\simulator',
    r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\learning\templates\learning'
]

skip_files = ['dashboard.html', 'dashboard_base.html']

for d in dirs_to_check:
    for filepath in glob.glob(os.path.join(d, '*.html')):
        filename = os.path.basename(filepath)
        if filename in skip_files:
            continue
            
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if '{% extends "base.html" %}' in content or "{% extends 'base.html' %}" in content:
            content = content.replace('{% extends "base.html" %}', '{% extends "users/dashboard_base.html" %}')
            content = content.replace("{% extends 'base.html' %}", '{% extends "users/dashboard_base.html" %}')
            content = content.replace('{% block content %}', '{% block dashboard_content %}')
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print('Updated ' + filename)
