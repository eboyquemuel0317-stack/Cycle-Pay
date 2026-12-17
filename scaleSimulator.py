# scale_simulator.py - pretends to be the hardware weighing scale
# the real scale does the same thing: weigh first, then POST the weight to the website
#
# how to use (the website must be running first):
#   python scale_simulator.py 4.5      -> puts 4.5 kg of laundry on the scale
#   press Ctrl+C                       -> takes the laundry off (sends 0 kg)

import sys
import os
import time
import random
import httpx

URL = os.environ.get("SCALE_URL", "http://localhost:8000/api/scale/report")
KEY = os.environ.get("SCALE_DEVICE_KEY", "scale-demo-key")   # must match the key in app.py


def send(weight, stable):
    # this is the message the real hardware also sends (JSON + the secret key in the header)
    try:
        httpx.post(URL, json={"weight_kg": round(weight, 2), "stable": stable},
                   headers={"X-Scale-Key": KEY}, timeout=3.0)
    except Exception as error:
        print("could not reach the website:", error)


# the weight we want to pretend, taken from the command line
target = float(sys.argv[1]) if len(sys.argv) > 1 else 4.5
print("Scale is on. Sending to", URL)

try:
    # 1) empty scale for 2 seconds
    print("scale is empty...")
    for _ in range(2):
        send(0.0, True)
        time.sleep(1)

    # 2) laundry is placed, the number goes up and wobbles (not stable yet)
    print("laundry placed, weighing...")
    for step in range(1, 5):
        wobble = target * (step / 4) + random.uniform(-0.3, 0.3)
        send(max(wobble, 0.0), False)
        time.sleep(1)

    # 3) the number stopped moving, so the scale says stable and keeps sending it every second
    print("stable at", target, "kg. Press Ctrl+C to take the laundry off.")
    while True:
        send(target, True)
        time.sleep(1)

except KeyboardInterrupt:
    # laundry taken off the scale
    send(0.0, True)
    print("\nlaundry removed, scale is empty again.")