import collections

# Im sensor-gateway
recent_water_levels = collections.deque(maxlen=60)

def on_water_level_message(client, userdata, msg):
   """
    In-Memory-Buffer in Gateway for water-sensor data small history
   :param client:
   :param userdata:
   :param msg:
   :return:
   """
   payload = json.loads(msg.payload)
   recent_water_levels.append({
        "value": payload["value_cm"],
        "timestamp": payload["timestamp"]
    })

# TODO: water_level_alert: Sensor publishes value -> Gateway check the threshold -> if necessary Alarm-Topic
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
   on_water_level_message("client", "userdata",  "msg");