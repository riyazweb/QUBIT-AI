import re

dashboard_base_path = r'c:\Users\shash\OneDrive\Desktop\QuantumAI Assistant\templates\users\dashboard_base.html'

with open(dashboard_base_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Remove hardcoded 'active' class from Dashboard and its text-white class
content = content.replace('class="nav-item-link active"', 'class="nav-item-link"')
content = content.replace('fa-table-cells-large text-white', 'fa-table-cells-large"')

# Add javascript to set active class based on URL
js_code = '''
<script>
    document.addEventListener("DOMContentLoaded", function() {
        const links = document.querySelectorAll(".nav-item-link");
        const currentUrl = window.location.pathname;
        
        // First remove any existing active class
        links.forEach(link => link.classList.remove("active"));
        
        // Find best match
        let bestMatch = null;
        let longestMatch = 0;
        
        links.forEach(link => {
            const href = link.getAttribute("href");
            if (href && currentUrl.startsWith(href)) {
                if (href.length > longestMatch) {
                    longestMatch = href.length;
                    bestMatch = link;
                }
            }
        });
        
        if (bestMatch) {
            bestMatch.classList.add("active");
        } else if (currentUrl === "/dashboard/" || currentUrl === "/users/") {
            // Fallback for dashboard
            document.querySelector('.nav-item-link[href="/users/"]').classList.add("active");
        }
    });
</script>
</body>
'''

# Replace </body> if it exists, otherwise append to end of main wrapper
if '</body>' in content:
    content = content.replace('</body>', js_code)
else:
    # Just append before closing HTML tags or at the end
    content = content + js_code.replace('</body>', '')

with open(dashboard_base_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('Updated dashboard_base.html for dynamic active links')
