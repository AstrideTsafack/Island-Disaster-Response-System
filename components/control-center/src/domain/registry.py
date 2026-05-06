from models.unit import Unit

class Registry:
    """In -memory store of registered units (vehicles, sensors, cameras, charging stations)
    """
    # TODO: add ENUM for the units and maybe possible to pass it as param in init
    def __init__(self, persistent_file: str = None) -> None:
        self._persistent_file = persistent_file
        _vehicles_list = []
        _sensors_list = []
        _cameras_list = []
        _charging_station_list = []


    def add_unit(self, unit: Unit) -> None:
        if unit.type == "vehicle":
            self._vehicles_list.append(unit)
        elif unit.type == "sensor":
            self._sensors_list.append(unit)
        elif unit.type == "camera":
            self._cameras_list.append(unit)
        elif unit.type == "charging_station":
            self._charging_station_list.append(unit)
        else:
            return None

    def list_units(self, unit_type: str) -> List[Unit]:
        if unit.type == "vehicle":
           return self._vehicles_list
        elif unit.type == "sensor":
            return self._sensors_list
        elif unit.type == "camera":
            return self._cameras_list
        elif unit.type == "charging_station":
            return self._charging_station_list
        else:
            return None

    def remove_unit(self, unit: Unit) -> None:
        if unit.type == "vehicle":
            self._vehicles_list.remove(unit)
        elif unit.type == "sensor":
            self._sensors_list.remove(unit)
        elif unit.type == "camera":
            self._cameras_list.remove(unit)
        elif unit.type == "charging_station":
            self._charging_station_list.remove(unit)
        else:
            return None

    def _save(self):
        """Save units ( vehicles, sensors, cameras, charging_stations ) list to a persistent file
        """

        snapshot = {
            "vehicles": self._vehicles_list,
            "sensors": self._sensors_list,
            "cameras": self._cameras_list,
            "charging_stations": self._charging_station_list
        }

        try:
            with open(self._persistent_file, "w") as persistent_file:
                json.dump(snapshot, persistent_file, indent=2)

        except Exception as e:
            print(e)

    def _load(self):
        try:
            with open(self._persistent_file, "r") as persistent_file:
                snapshot = json.load(persistent_file)

                self._vehicles_list = snapshot["vehicles"]
                self._sensors_list = snapshot["sensors"]
                self._cameras_list = snapshot["cameras"]
                self._charging_station_list = snapshot["charging_stations"]

        except Exception as e:
            print(e)
