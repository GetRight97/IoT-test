import requests
import time
import random

TOKEN = "zCZT7RVONwk99tIyWQ6w"

URL = f"http://localhost:8080/api/v1/{TOKEN}/telemetry"

heating_valve = 0  #Это процент открытия клапана нагрева.
cooling_valve = 0  #То же самое, только для охлаждения.
damper_position = 100  #Воздушная заслонка.
running = True  #Это статус установки.
filter_clogged = False   #Пока фильтр чистый если грязный то тру

supply_temperature = 20.0
outdoor_temperature = 5.0
setpoint = 22.0
humidity = 45.0
filter_pressure = 100.0
supply_fan_speed = 70
exhaust_fan_speed = 70

while True:
	supply_temperature += (setpoint - supply_temperature) * 0.1
	supply_temperature += random.uniform(-0.2, 0.2)
	filter_pressure += random.uniform(0.0, 0.3)
	filter_clogged = filter_pressure > 200  #после 200 — фильтр считается загрязненным
	alarm = filter_pressure > 250   #после 250 — уже возникает авария
	if running:
		 damper_position = 100  #установка работает → заслонка открыта
	else:
		 damper_position = 0   #установка остановлена → заслонка закрыта

	temperature_error = setpoint - supply_temperature
	heating_valve = max(0, min(100, temperature_error * 20))  #То есть чем холоднее относительно уставки, тем сильнее открывается клапан нагрева.
	cooling_valve = max(0, min(100, -temperature_error * 20)) #Логика обратная.
	humidity += random.uniform(-0.3, 0.3)
	humidity = max(30, min(70, humidity))

	telemetry = {
        	"supply_temperature": round(supply_temperature, 2),
        	"outdoor_temperature": outdoor_temperature,
		"setpoint": setpoint,
		"humidity": round(humidity, 1),
		"filter_pressure": round(filter_pressure, 1),
	        "supply_fan_speed": supply_fan_speed,
		"exhaust_fan_speed": exhaust_fan_speed,
		"heating_valve": round(heating_valve, 1),
		"cooling_valve": round(cooling_valve, 1),
		"damper_position": damper_position,

		"running": running,
		"filter_clogged": filter_clogged,
		"alarm": alarm
	}
	requests.post(URL, json=telemetry)
	print(telemetry)
	time.sleep(5)
