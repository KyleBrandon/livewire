# LiveWire - IoT Relay Controller

A MicroPython-based REST API service for controlling 8-channel relay switches on Raspberry Pi Pico W hardware.

## Overview

LiveWire provides HTTP endpoints to control GPIO pins connected to relay switches, enabling remote control of electrical devices through a simple REST API. The service runs directly on Raspberry Pi Pico W microcontroller hardware.

## Features

- **8-Channel Control**: Individual control of 8 relay channels via GPIO pins
- **REST API**: Simple HTTP endpoints for getting and setting relay states
- **WiFi Connectivity**: Wireless network connectivity for remote access
- **Environment Configuration**: Secure WiFi credential management via environment variables

## Hardware Requirements

- Raspberry Pi Pico W microcontroller
- 8-channel relay module
- Appropriate wiring between GPIO pins and relay inputs

### GPIO Pin Mapping

| Channel | GPIO Pin |
|---------|----------|
| 1       | 21       |
| 2       | 20       |
| 3       | 19       |
| 4       | 18       |
| 5       | 17       |
| 6       | 16       |
| 7       | 15       |
| 8       | 14       |

## API Endpoints

### Get All Channel States
```http
GET /api/v1/power
```
Returns the current state of all channels.

### Get Single Channel State
```http
GET /api/v1/power/{channel}
```
Returns the state of a specific channel (1-8).

### Set Channel State
```http
POST /api/v1/power
Content-Type: application/json

{
  "channel": "1",
  "state": 1
}
```
Sets a channel to on (1) or off (0).

## Configuration

### Environment Variables

Set these environment variables before running the application:

| Variable | Required | Description |
|----------|----------|-------------|
| `WIFI_SSID` | Yes | WiFi network name |
| `WIFI_PASSWORD` | Yes | WiFi network password |
| `WIFI_HOST` | No | Device hostname (defaults to "livewire") |

### Example Configuration
```bash
export WIFI_SSID="your-wifi-network"
export WIFI_PASSWORD="your-wifi-password"
export WIFI_HOST="relay-controller"
```

## Installation & Deployment

1. **Setup MicroPython Environment**
   - Install MicroPython on your Raspberry Pi Pico W
   - Install the `phew` library dependency

2. **Configure Environment Variables**
   - Set the required WiFi credentials as environment variables
   - Optionally set a custom hostname

3. **Deploy Application**
   - Copy `main.py` to the Pico W
   - The application will start automatically and connect to WiFi

4. **Verify Connection**
   - Check console output for WiFi connection details
   - The device IP address will be displayed upon successful connection

## Testing

Use curl to test the API:

```bash
# Get all channel states
curl http://<device-ip>/api/v1/power

# Get specific channel state
curl http://<device-ip>/api/v1/power/1

# Set channel 3 to ON
curl -X POST -H "Content-Type: application/json" \
     -d '{"channel": "3", "state": 1}' \
     http://<device-ip>/api/v1/power

# Set channel 1 to OFF
curl -X POST -H "Content-Type: application/json" \
     -d '{"channel": "1", "state": 0}' \
     http://<device-ip>/api/v1/power
```

## Development

The codebase uses MicroPython and is structured as follows:

- **main.py**: Core application with WiFi setup and REST API server
- **venv/**: Python virtual environment for development dependencies

## Security Notes

- WiFi credentials are handled via environment variables (not hardcoded)
- The service runs on the local network only
- Consider network security measures for production deployments

## Troubleshooting

- **WiFi Connection Issues**: Verify SSID and password environment variables are set correctly
- **API Not Responding**: Check device IP address and network connectivity
- **Relay Not Switching**: Verify GPIO pin connections and relay module power supply