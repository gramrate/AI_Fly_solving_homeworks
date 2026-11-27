---
name: dependencies-report
description: Produce a factual machine-readable inventory of project dependencies.
---

Read requirements.txt. Save dependencies.json as an object with dependencies: an array of objects with name and constraint fields. Ignore blank lines and comments. Preserve the exact constraint string, use an empty string if unpinned. Sort by name. Do not invent versions, vulnerability findings or network results. Validate the output as JSON before finishing.
