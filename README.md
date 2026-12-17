# CyclePay Laundry

Run the website:
    pip install -r requirements.txt
    set MQTT_PREFIX=cyclepay-yourname-8431      (PowerShell: $env:MQTT_PREFIX="...")
    set XENDIT_SECRET_KEY=...   set XENDIT_WEBHOOK_TOKEN=...
    uvicorn main:app --reload
Fake scale (second terminal):  python fake_scale.py   (type kg, 0 = removed)   or   python scaleSimulator.py 4.5
ESP32: edit the settings at the top of esp32/main.py, save it to the ESP32 as main.py with Thonny.
Emergency stop: publish ON / OFF to <MQTT_PREFIX>/station1/estop
Wiring: see wiring-diagram.png (HL-52S, both relays, motor turns right and left). Test first with esp32/test_sample.py.
