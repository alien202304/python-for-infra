import re
from pathlib import Path

with open("/var/log/lastlog", "r") as f:
    lines_count = f.readlines()
    print (f"Общее кол-во строк в файле равно {lines_count}")
    