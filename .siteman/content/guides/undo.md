---
title: "Undo a home change"
description: "Use minix undo to discard an unapplied edit or restore the previous saved home."
weight: 30
---

Run `minix undo` to undo the latest home change. If Minix has unapplied edits, it drops those edits. Otherwise, it returns to the save before the latest one and applies that home.

```sh
minix undo
```

Minix uses the same workspace selection rules as `minix apply`. Pass `--dir` when the target workspace is not the current folder.
