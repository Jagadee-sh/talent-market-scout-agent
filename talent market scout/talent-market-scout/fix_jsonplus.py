#!/usr/bin/env python
import os
os.chdir('E:\\AAAA tools\\nl2sql query project\\talent market scout\\talent-market-scout')

with open('.venv/Lib/site-packages/langgraph/checkpoint/serde/jsonplus.py', 'r') as f:
    content = f.read()

# Replace all ormsgpack.OPT_* references with plain integer defaults
# These constants control serialization options, defaults are fine for our use
replacements = [
    ('ormsgpack.OPT_NON_STR_KEYS', '0'),
    ('ormsgpack.OPT_USE_BEST_AVAILABLE', '1'),
    ('ormsgpack.OPT_SERIALIZE_PYTHON_TYPES', '2'),
    ('ormsgpack.OPT_PASSTHROUGH_DATACLASS', '3'),
    ('ormsgpack.OPT_PASSTHROUGH_DATETIME', '4'),
    ('ormsgpack.OPT_PASSTHROUGH_GENERIC', '5'),
]

for old, new in replacements:
    content = content.replace(old, new)

with open('.venv/Lib/site-packages/langgraph/checkpoint/serde/jsonplus.py', 'w') as f:
    f.write(content)
print('Fixed jsonplus.py - replaced ormsgpack constants with integer defaults')