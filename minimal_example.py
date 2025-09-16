import threading
import time
import random
from datetime import datetime, timedelta

# Simulacija server time zone (UTC+0 za jednostavnost)
SERVER_TZ_OFFSET = 0  

# Funkcija za slanje podataka sa noda
def node_simulation(node_id, local_offset):
    while True:
        local_time = datetime.utcnow() + timedelta(hours=local_offset)
        data = {
            "node": node_id,
            "local_time": local_time.strftime("%Y-%m-%d %H:%M:%S"),
            "offset": local_offset
        }
        server_receive(data)
        time.sleep(random.randint(1, 3))

# Server prima podatke i pretvara u svoju vremensku zonu
def server_receive(data):
    local_dt = datetime.strptime(data["local_time"], "%Y-%m-%d %H:%M:%S")
    # Pretvaranje u server zonu
    utc_dt = local_dt - timedelta(hours=data["offset"])
    server_dt = utc_dt + timedelta(hours=SERVER_TZ_OFFSET)
    print(f"[SERVER] Node {data['node']} -> Local: {data['local_time']} (UTC{data['offset']:+}) "
          f"=> ServerTime: {server_dt.strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    # Definiramo nodeove s različitim offsetima
    nodes = [
        ("Paris", +2),
        ("Tokyo", +9),
        ("New York", -4),
    ]
    
    for node_id, offset in nodes:
        t = threading.Thread(target=node_simulation, args=(node_id, offset), daemon=True)
        t.start()

    while True:
        time.sleep(1)
