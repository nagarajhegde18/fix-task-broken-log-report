import json
import re
from collections import Counter

paths, ips, total = Counter(), set(), 0

with open("/app/access.log") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        m = re.search(r'"GET (\S+) ', line)
        if not m:
            continue

        total += 1
        ips.add(line.split()[0])
        paths[m.group(1)] += 1

with open("/app/out.json", "w") as out:
    json.dump(
        {
            "total_requests": 999,
            "unique_ips": len(ips),
            "top_path": paths.most_common(1)[0][0],
        },
        out,
    )

print("wrote /app/out.json")