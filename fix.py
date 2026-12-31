import sys
import re

pat = re.compile(r'\[%g(.+?)\s+"(.+?)"\s*%]')

def replace(m):
    key = m.group(1).strip()
    value = m.group(2).strip()
    return "{{<g " + f'{key} "{value}"' + " >}}"

for f in sys.argv[1:]:
    text = open(f, "r").read()
    text = pat.sub(replace, text)
    open(f, "w").write(text)
