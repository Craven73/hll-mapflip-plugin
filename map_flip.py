from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import discord

from rcon.rcon import Rcon, StructuredLogLineWithMetaData
from rcon.user_config.rcon_server_settings import RconServerSettingsUserConfig
from rcon.utils import get_server_number
from rcon.maps import Layer

from typing import Dict, List, Tuple  

# Constants for customization
# Server number you would like to run on
ACTIVE_SERVERS = [2]
# Disable flip when more players in the server
MAX_PLAYERS = 15
# Command keyword
MAP_COMMAND = "!map"


# Generate a dict with the data we nee
# {
#     mapKey: {
#         id: str
#         short_name: str
#     }
#     ...
# }
def filter_maps(layers: List[Layer]) -> Dict[str, Dict[str, str]]:
    filtered: Dict[str, Dict[str, str]] = {}
    for layer in layers:
        if layer.game_mode != "warfare":
            continue

        tag = layer.map.tag.lower()
        if tag == "brc":
            tag = "smd"  

        env = layer.environment.lower()

        environment = env[0]
        if env == "dusk":
            environment = "n"
        elif env == "dawn":
            environment = "m"

        key = f"{tag}-{environment}"
        short_name = layer.map.shortname + " " + env.capitalize()

        filtered[key] = {
            "id": layer.id,
            "short_name": short_name,
        }

    return filtered

# Parse map data into a message that can be sent to the rcon
def generate_valid_map_message(mapped: Dict[str, Dict[str, str]]) -> str:
    lines = []
    for key, info in mapped.items():
        lines.append(f"{key} - {info['short_name']}")
    return "\n".join(lines) + ("\n" if lines else "")

# Common error message provide valid map keys
def message_player_error(rcon: Rcon, player_id: str, map_data: Dict[str, Dict[str, str]]):
    msg = "Invalid map command. Please proved one arguement. The message should look like:\n!map phl-n\n\nValid Map Keys:\n"
    valid_maps_msg = generate_valid_map_message(map_data)

    rcon.message_player(
        player_id=player_id,
        message= msg + valid_maps_msg,
        by="map_flip",
        save_message=False
    )


def map_flip_command(rcon: Rcon, struct_log: StructuredLogLineWithMetaData) -> None:
    # Only run on intended servers
    server_number = int(get_server_number())

    if server_number not in ACTIVE_SERVERS:
        return 

    # Extract message
    chat_message: str | None = struct_log["sub_content"]
    if chat_message is None:
        return
    
    # Check if uses command keyword
    if not chat_message.startswith(MAP_COMMAND): 
        return

    # Extract player
    player_id: str | None = struct_log["player_id_1"]
    if player_id is None:
        return

    # Get and parse map data from rcon
    layers = rcon.get_maps()                 
    map_data = filter_maps(layers)             

    # Validate the used passed in a map
    parts = chat_message.lower().split()
    if len(parts) != 2:
        message_player_error(rcon, player_id, map_data)
        return


    # Disable if too many people are in the server to prevent trolling
    info = rcon.get_status()
    player_count = info["current_players"]
    if player_count > MAX_PLAYERS: 
        rcon.message_player(
            player_id=player_id,
            message="Map flip disabled when player count greater than: " + str(MAX_PLAYERS),
            by="map_flip",
            save_message=False
        )
        return
    
    # Validate a valid map key was entered
    entered_key = parts[1]
    if entered_key not in map_data.keys():
        message_player_error(rcon, player_id, map_data)
        return

    # Flip map and inform user
    selected_map = map_data[entered_key]["id"]
    rcon.set_map(selected_map)
    rcon.message_player(
        player_id=player_id,
        message="Flipping to: " + selected_map,
        by="map_flip",
        save_message=False
    )
