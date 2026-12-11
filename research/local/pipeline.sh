#!/bin/bash
# Full overnight pipeline after item freeze. Resumable: rerunning skips finished jobs.
cd "$(dirname "$0")"
P=python3
unload() { curl -s localhost:11434/api/generate -d "{\"model\":\"$1\",\"keep_alive\":0}" >/dev/null; sleep 5; }
L() { $P -c "import sys; sys.path.insert(0,'.'); from common import log; log(sys.argv[1])" "$1"; }
L "[pipeline] start"
# ---- 27B core ----
$P core.py name --model qwen3.8:27b
$P core.py A
$P core.py B
$P core.py C
$P core.py Cy
$P core.py D
$P core.py E
$P core.py F
unload qwen3.8:27b
# ---- 8B size axis + court member ----
$P core.py A --model qwen3:8b --framings self,named,other,neutral
$P core.py name --model qwen3:8b
unload qwen3:8b
# ---- Gemma court member ----
$P core.py A --model gemma3:12b --framings self,other,neutral
$P core.py name --model gemma3:12b
$P courts.py seq --pos 2 --model gemma3:12b
unload gemma3:12b
$P courts.py seq --pos 3 --model qwen3:8b
unload qwen3:8b
# ---- back to 27B: sequential third speaker, court reviews, architect chain ----
$P courts.py seq --pos 3 --model qwen3.8:27b
$P courts.py reviews
$P chain.py --arms none,lina,hatraah,random --seeds 5 --gens 6 --framing successor
L "[pipeline] main pipeline done"
