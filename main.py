from phew import server, connect_to_wifi
import machine
import json
import network
import time
import os

channel_1 = machine.Pin(21, machine.Pin.OUT)
channel_2 = machine.Pin(20, machine.Pin.OUT)
channel_3 = machine.Pin(19, machine.Pin.OUT)
channel_4 = machine.Pin(18, machine.Pin.OUT)
channel_5 = machine.Pin(17, machine.Pin.OUT)
channel_6 = machine.Pin(16, machine.Pin.OUT)
channel_7 = machine.Pin(15, machine.Pin.OUT)
channel_8 = machine.Pin(14, machine.Pin.OUT)


channels = {
    "1": channel_1,
    "2": channel_2,
    "3": channel_3,
    "4": channel_4,
    "5": channel_5,
    "6": channel_6,
    "7": channel_7,
    "8": channel_8,
}

HOST = os.getenv("WIFI_HOST", "livewire")
SSID = os.getenv("WIFI_SSID")
PASSWORD = os.getenv("WIFI_PASSWORD")

if not SSID or not PASSWORD:
    raise ValueError("WIFI_SSID and WIFI_PASSWORD environment variables must be set")

wlan = network.WLAN(network.STA_IF)
if not wlan.isconnected():
    wlan.active(True)
    wlan.config(hostname=HOST)
    wlan.connect(SSID, PASSWORD)
    while not wlan.isconnected():
        pass

host = network.hostname()
print("Wifi connected as {}/{}, net={}, gw={}, dns={}".format(host, *wlan.ifconfig()))


@server.route("/api/v1/power", methods=["GET"])
def get_power_all(request):
    results = []
    for k, v in channels.items():
        results.append({"channel": k, "state": v.value()})

    return (json.dumps(results), 200, {"Content-Type": "application/json"})


@server.route("/api/v1/power/<channel>", methods=["GET"])
def get_power(request, channel):

    ch = channels[channel]

    return (
        json.dumps({"channel": channel, "state": ch.value()}),
        200,
        {"Content-Type": "application/json"},
    )


@server.route("/api/v1/power", methods=["POST"])
def update_power(request):
    ch = channels[request.data["channel"]]
    # turn the power off if the status is 0, anything else turns it on
    if request.data["state"] == 0:
        ch.low()
    else:
        ch.high()

    return (
        json.dumps({"message": "Command sent successfully!"}),
        200,
        {"Content-Type": "application/json"},
    )


@server.catchall()
def catchall(request):
    return (
        json.dumps({"message": "URL not found!"}),
        404,
        {"Content-Type": "application/json"},
    )


server.run()
