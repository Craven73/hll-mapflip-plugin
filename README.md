Do what this person says https://github.com/ElGuillermo/HLL_CRCON_Live_topstats

but this in `hooks.py`
```py
import custom_tools.map_flip as map_flip
...
@on_chat
def livetopstats_onchat(rcon: Rcon, struct_log: StructuredLogLineWithMetaData):
  map_flip.map_flip_command(rcon, struct_log)
```
