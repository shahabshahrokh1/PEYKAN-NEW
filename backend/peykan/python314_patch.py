"""
Temporary workaround for Python 3.14 compatibility with Django 5.1.5
This patches the Context.__copy__ method to work with Python 3.14

WARNING: This is a temporary fix. The proper solution is to:
1. Downgrade to Python 3.12 or 3.13, OR
2. Wait for Django 5.2 with official Python 3.14 support

Apply this patch by importing it in your settings.py or wsgi.py
"""

import sys
from django.template import context


def patch_context_copy():
    """Patch Django's Context.__copy__ to work with Python 3.14"""
    
    def patched_copy(self):
        """
        Fixed __copy__ that handles Python 3.14's super() object properly
        """
        import copy as copy_module
        
        # Create a new instance
        if self.__class__.__name__ == 'RequestContext':
            # RequestContext needs special handling
            duplicate = self.__class__(self.request, dict_=None)
        else:
            duplicate = self.__class__()
        
        # Clear the default dicts that __init__ might have added
        duplicate.dicts = []
        
        # Copy the dicts stack
        for d in self.dicts:
            if hasattr(d, 'copy'):
                duplicate.dicts.append(d.copy())
            else:
                # Handle super() objects and other non-dict objects
                try:
                    duplicate.dicts.append(dict(d))
                except (TypeError, ValueError):
                    # If we can't convert it, just append it as-is
                    duplicate.dicts.append(d)
        
        # Copy render_context if it exists
        if hasattr(self, 'render_context'):
            if hasattr(self.render_context, 'copy'):
                duplicate.render_context = self.render_context.copy()
            else:
                duplicate.render_context = copy_module.deepcopy(self.render_context)
        
        # Copy all important attributes
        attrs_to_copy = [
            '_use_l10n', 'autoescape', '_processors_index', 
            'template_name', 'template', 'engine'
        ]
        
        for attr in attrs_to_copy:
            if hasattr(self, attr):
                try:
                    setattr(duplicate, attr, getattr(self, attr))
                except (AttributeError, TypeError):
                    pass
        
        return duplicate
    
    context.Context.__copy__ = patched_copy
    print("✓ Applied Python 3.14 compatibility patch for Django Context")


# Apply the patch when this module is imported
if sys.version_info >= (3, 14):
    try:
        patch_context_copy()
    except Exception as e:
        print(f"⚠ Warning: Failed to apply Python 3.14 patch: {e}")
        print("  Consider downgrading to Python 3.12 or 3.13")
