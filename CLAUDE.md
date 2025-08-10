# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a MicroPython IoT project for controlling 8-channel relay switches via a REST API. The system runs on microcontroller hardware and provides HTTP endpoints to control GPIO pins connected to relays.

## Architecture

- **main.py**: Core application with WiFi setup and REST API server
  - Uses the `phew` library for HTTP server functionality
  - Configures 8 GPIO pins (14-21) as output channels for relay control
  - Provides REST endpoints for getting/setting channel states
  - Uses environment variables for WiFi configuration
- **power.sh**: Bash script for testing power control via curl
- **test.sh**: Simple curl test script for API validation

## Hardware Configuration

The system controls 8 channels mapped to GPIO pins:
- Channel 1: Pin 21
- Channel 2: Pin 20
- Channel 3: Pin 19
- Channel 4: Pin 18
- Channel 5: Pin 17
- Channel 6: Pin 16
- Channel 7: Pin 15
- Channel 8: Pin 14

## API Endpoints

- `GET /api/v1/power` - Get all channel states
- `GET /api/v1/power/<channel>` - Get specific channel state
- `POST /api/v1/power` - Set channel state (JSON body: `{"channel": "1", "state": 1}`)

## Development Environment

This is a MicroPython project that runs on embedded hardware. The Python virtual environment is set up in `venv/`.

## Testing

Use the provided shell scripts for testing:
```bash
# Test specific channel control
./power.sh <channel> <state>  # state: 0 or 1

# Basic API test
./test.sh
```

## Environment Variables

The following environment variables must be set before running the application:
- `WIFI_SSID`: WiFi network name (required)
- `WIFI_PASSWORD`: WiFi network password (required)
- `WIFI_HOST`: Device hostname (optional, defaults to "livewire")

## Deployment

The main application runs directly on the microcontroller hardware. Set the required environment variables for WiFi connectivity before deployment.