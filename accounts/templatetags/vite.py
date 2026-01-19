import json
from django import template
from django.conf import settings
from django.utils.safestring import mark_safe

register = template.Library()

@register.simple_tag
def vite_hmr_client():
    if getattr(settings, 'VITE_DEV_MODE', False):
        return mark_safe(f'<script type="module" src="{settings.VITE_SERVER_URL}/@vite/client"></script>')
    return ""

@register.simple_tag
def vite_asset(path):
    """
    Renders script/link tags for an asset.
    path: Path to asset relative to vite root (e.g., 'src/main.js')
    """
    if getattr(settings, 'VITE_DEV_MODE', False):
        return mark_safe(f'<script type="module" src="{settings.VITE_SERVER_URL}/{path}"></script>')
    
    # Prod mode: Read manifest
    manifest_path = getattr(settings, 'VITE_MANIFEST_PATH', None)
    if not manifest_path:
        return mark_safe("<!-- VITE_MANIFEST_PATH not configured -->")
        
    try:
        with open(manifest_path, 'r') as f:
            manifest = json.load(f)
    except FileNotFoundError:
        return mark_safe(f"<!-- Vite manifest not found at {manifest_path} -->")
    
    # Manifest keys are typically relative to root, e.g. "src/main.js"
    if path in manifest:
        entry = manifest[path]
        tags = []
        # Main script file
        file_path = entry.get('file')
        if file_path:
            # Assumes STATIC_URL includes trailing slash, and we map dist/
            # If STATICFILES_DIRS maps 'static/dist' to logical 'static/dist', then URL is '.../static/dist/...'
            # settings.STATIC_URL usually '/static/'
            # We want '/static/dist/assets/index.js'
            url = f"{settings.STATIC_URL}dist/{file_path}"
            tags.append(f'<script type="module" src="{url}"></script>')
            
        # CSS files associated with this chunk
        css_files = entry.get('css', [])
        for css in css_files:
            url = f"{settings.STATIC_URL}dist/{css}"
            tags.append(f'<link rel="stylesheet" href="{url}">')
            
        return mark_safe('\n'.join(tags))
    
    return mark_safe(f"<!-- Asset {path} not in manifest -->")
