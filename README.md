# Overview 
Allows players to flip the map in game using chat commands. This is done with the `!map` command when the player count is less than 15
# Install
Taking most of the install instructions from here://github.com/ElGuillermo/HLL_CRCON_Live_topstats
- Navigate to your rcons directory `hll_rcon_tool`
- If you don't already have install the restart script `wget https://raw.githubusercontent.com/ElGuillermo/HLL_CRCON_restart/refs/heads/main/restart.sh`
> To make this restart script run faster I suggest running the `pwd` command and copying the output and then running `nano restart.sh`and setting the variable `CRCON_folder_path=""` to the path you just copied. To save `ctrl + x` -> `y` -> `enter`
- If you haven't already make an install directory `mkdir custom_tools`
- Navigate into this directory `cd custom_tools`
- Download the map flip plugin `wget https://raw.githubusercontent.com/Craven73/hll-mapflip-plugin/refs/heads/main/map_flip.py`
> Checkout the config section to customize. You are going to want to double check the `ACTIVE_SERVERS` variable
- Now we need to update the hooks file. Assuming your are still in the custom_tools directory run `nano ../rcon/hooks.py`
- At the top of the file we need to import the plugin
```py
import custom_tools.map_flip as map_flip
```
- At the bottom of the file add
```py
@on_chat
def mapflip_onchat(rcon: Rcon, struct_log: StructuredLogLineWithMetaData):
  map_flip.map_flip_command(rcon, struct_log)
```
- Run the restart script `sh ../restart.sh`

# Config
There are 3 variables at the top of the file for some customization 
- `ACTIVE_SERVERS`: a list containing all the servers that you want it active on. I assume your pub servers are probably number 1. So this will probably be need to changed to 2 or greater depending on how many servers you have and which is your event server
- `MAX_PLAYERS`: The command will disable when there are more than this number of people in the server. This is to reduce trolling, while other people are trying to prep or host and event
- `MAP_COMMAND`: Command key word
