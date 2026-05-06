import socket
import os

def render_page(vehicles, sensors, infrastructure):
    """Baut die gesamte HTML-Seite."""
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta http-equiv="refresh" content="5">
    <title>Disaster Island Dashboard</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, sans-serif;
            margin: 40px;
            background: #f8f9fa;
            color: #333;
        }}
        h1 {{ color: #1F4E79; }}
        h2 {{ color: #555; margin-top: 30px; }}
        .stats {{ display: flex; gap: 20px; margin: 20px 0; }}
        .stat {{
            background: white; padding: 20px; border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            flex: 1; text-align: center;
        }}
        .stat-number {{ font-size: 36px; font-weight: bold; color: #1F4E79; }}
        .stat-label {{ color: #888; margin-top: 5px; }}
        table {{
            width: 100%; border-collapse: collapse;
            background: white; border-radius: 8px; overflow: hidden;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #eee; }}
        th {{ background: #1F4E79; color: white; }}
        tr:last-child td {{ border-bottom: none; }}
    </style>
</head>
<body>
    <h1>Disaster Island — Live Lagebild</h1>
    <p><small>Letzte Aktualisierung jetzt — automatischer Refresh alle 5 Sekunden.</small></p>

    <div class="stats">
        <div class="stat">
            <div class="stat-number">{len(vehicles)}</div>
            <div class="stat-label">Fahrzeuge</div>
        </div>
        <div class="stat">
            <div class="stat-number">{len(sensors)}</div>
            <div class="stat-label">Sensoren</div>
        </div>
        <div class="stat">
            <div class="stat-number">{len(infrastructure)}</div>
            <div class="stat-label">Infrastruktur</div>
        </div>
    </div>

    <h2>Fahrzeuge</h2>
    {render_table(vehicles, ["id", "type", "battery", "status"])}

    <h2>Sensoren</h2>
    {render_table(sensors, ["id", "type", "position"])}

    <h2>Infrastruktur</h2>
    {render_table(infrastructure, ["id", "type"])}
</body>
</html>
"""


# ─── HTTP-Server ───────────────────────────────────────────────────

def serve():
    DASHBOARD_PORT = int(os.getenv("DASHBOARD_PORT", "3000"))
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind(("0.0.0.0", DASHBOARD_PORT))
    sock.listen(8)
    print(f"Dashboard lauscht auf Port {DASHBOARD_PORT}")

    while True:
        conn, addr = sock.accept()
        try:
            request_bytes = conn.recv(4096)
            request_line = request_bytes.split(b"\r\n")[0].decode(errors="replace")
            print(f"Request von {addr}: {request_line}")

            # Frische Daten holen
            vehicles = fetch_json("/vehicles")
            sensors = fetch_json("/sensors")
            infrastructure = fetch_json("/infrastructure")

            # HTML rendern
            html = render_page(vehicles, sensors, infrastructure)
            body = html.encode("utf-8")
            response = (
                           f"HTTP/1.1 200 OK\r\n"
                           f"Content-Type: text/html; charset=utf-8\r\n"
                           f"Content-Length: {len(body)}\r\n"
                           f"Connection: close\r\n"
                           f"\r\n"
                       ).encode("ascii") + body

            conn.sendall(response)
        except Exception as e:
            print(f"Fehler bei Request: {e}")
        finally:
            conn.close()


def main():
    pass



if __name__ == "__main__":
  serve()