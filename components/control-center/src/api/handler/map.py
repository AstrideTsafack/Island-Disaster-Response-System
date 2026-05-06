

def extract_map_grid(map_file: str) -> list:
    """
    Extract the island map from a map file and as a grid
    :param map_file: path to map file
    :return: list of island maps characters
    """
    with open(map_file, "r", encoding="UTF-8") as f:
        grid = [
            [char for char in row]
            for row in f.read().split("\n")
        ]

    return grid

def load_map_from_file(map_file: str) -> None:
    # Alternatively, if the key is MANDATORY, this will raise an error if it's missing
    map = os.getenv("MAP_FILE", "map.txt")
    print("Generating island map...", map)
    if os.path.exists(map):
        island_map = load_map(map)
    else:
        print("no file specified")
        island_map = None

    print("Generating island map...", len(island_map))