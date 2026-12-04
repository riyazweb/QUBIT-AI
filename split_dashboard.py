dashboard_path = r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\templates\users\dashboard.html'
dashboard_base_path = r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\templates\users\dashboard_base.html'

with open(dashboard_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

welcome_idx = -1
for i, line in enumerate(lines):
    if '<!-- Welcome Hero Banner -->' in line:
        welcome_idx = i
        break

main_close_idx = -1
for i, line in enumerate(lines):
    if '</main>' in line:
        main_close_idx = i
        break

right_sidebar_start = -1
for i, line in enumerate(lines):
    if '<!-- 3. RIGHT SIDEBAR PANEL: AI ASSISTANT CHAT & RECENT ACTIVITY -->' in line:
        right_sidebar_start = i
        break

right_sidebar_end = -1
for i in range(right_sidebar_start, len(lines)):
    if '</aside>' in lines[i]:
        right_sidebar_end = i + 1
        break

base_lines = lines[:welcome_idx] + ['            {% block dashboard_content %}{% endblock %}\n'] + lines[main_close_idx:right_sidebar_start] + ['        {% block right_sidebar %}{% endblock %}\n'] + lines[right_sidebar_end:]

with open(dashboard_base_path, 'w', encoding='utf-8') as f:
    f.writelines(base_lines)

dash_lines = ['{% extends "users/dashboard_base.html" %}\n', '{% load static %}\n\n', '{% block dashboard_content %}\n'] + lines[welcome_idx:main_close_idx] + ['{% endblock %}\n\n', '{% block right_sidebar %}\n'] + lines[right_sidebar_start:right_sidebar_end] + ['{% endblock %}\n']

with open(dashboard_path, 'w', encoding='utf-8') as f:
    f.writelines(dash_lines)

print('Successfully split dashboard.html into dashboard_base.html')
