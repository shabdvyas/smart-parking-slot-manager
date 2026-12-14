# Smart Parking Slot Manager

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)

Simulate a smart parking lot with typed slots, first-fit allocation, hourly billing and live occupancy.

## Features
- Separate slot pools for cars, bikes and EVs with their own hourly rates
- First-fit allocation that turns vehicles away cleanly when their section is full
- Billing rounded up to the full hour, with revenue and vehicles-served tracking
- Visual occupancy bars per vehicle type and nearest-free-slot lookup
- Built with dataclasses and a scripted day of arrivals and exits

## How to run
```bash
python3 smart_parking_slot_manager.py
```

## Author
Shabd Vyas — AI Engineer
Website: https://shabdvyas.in
LinkedIn: https://www.linkedin.com/in/shabdvyas
