import threading
import time
import httpx

weight = 4.5  # kasalukuyang timbang na ipapadala

def send_loop():
    while True:
        try:
            r = httpx.post(
                "http://127.0.0.1:8000/api/scale/report",
                json={"weight_kg": weight, "stable": True},
                headers={"x-scale-key": "scale-demo-key"},
            )
            print(f"[sent {weight} kg]", r.status_code, r.text)
        except Exception as e:
            print("error:", e)
        time.sleep(2)

threading.Thread(target=send_loop, daemon=True).start()

print("I-type ang timbang (hal. 4.5) o 0 para sa 'inalis ang laundry'. Ctrl+C para huminto.")
while True:
    try:
        weight = float(input("> "))
    except ValueError:
        print("Numero lang, hal. 0 o 4.5")