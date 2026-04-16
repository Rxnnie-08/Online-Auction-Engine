import socket
import threading
import time

HOST = "0.0.0.0"
PORT = 5000
AUCTION_DURATION = 180  # 3 minutes

clients = {}  # conn -> bidder name
clients_lock = threading.Lock()

# Auction items
items = {
    1: {"name": "Bike", "bid": 0, "bidder": None},
    2: {"name": "Painting", "bid": 0, "bidder": None},
    3: {"name": "Laptop", "bid": 0, "bidder": None},
    4: {"name": "Watch", "bid": 0, "bidder": None},
}

auction_end_time = time.time() + AUCTION_DURATION


def broadcast(msg):
    with clients_lock:
        for conn in clients:
            try:
                conn.sendall(msg.encode())
            except:
                pass


def handle_client(conn, addr):
    print(f"[CONNECTED] {addr}")

    try:
        name = conn.recv(1024).decode().strip()

        with clients_lock:
            clients[conn] = name

        conn.sendall(b"Registered successfully\n")
        print(f"[REGISTERED] {name}")

        while True:
            data = conn.recv(1024)
            if not data:
                break

            if time.time() > auction_end_time:
                conn.sendall(b"Auction ended\n")
                continue

            try:
                item_id, amount = map(int, data.decode().split())
            except:
                conn.sendall(b"Invalid format. Use: <item_id> <amount>\n")
                continue

            if item_id not in items:
                conn.sendall(b"Invalid item ID\n")
                continue

            item = items[item_id]

            if item["bidder"] == name:
                conn.sendall(b"You already have the highest bid\n")
                continue

            if amount <= item["bid"]:
                conn.sendall(b"Bid too low\n")
                continue

            item["bid"] = amount
            item["bidder"] = name

            update = (
                f"[UPDATE] {item['name']} (Item {item_id}) : "
                f"{amount} by {name}\n"
            )
            print(update.strip())
            broadcast(update)

    except Exception as e:
        print("[ERROR]", e)

    finally:
        with clients_lock:
            clients.pop(conn, None)
        conn.close()
        print(f"[DISCONNECTED] {addr}")


def auction_timer():
    time.sleep(AUCTION_DURATION)
    print("\n--- AUCTION ENDED ---")

    for item_id, item in items.items():
        if item["bidder"]:
            result = (
                f"{item['name']} (Item {item_id}) won by "
                f"{item['bidder']} @ {item['bid']}\n"
            )
        else:
            result = f"{item['name']} (Item {item_id}): No bids\n"

        print(result.strip())
        broadcast(result)


def start_server():
    print("[SERVER STARTED]")
    print("Auction Items:")
    for i, item in items.items():
        print(f"  {i} → {item['name']}")
    print(f"\nAuction duration: {AUCTION_DURATION} seconds\n")

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    threading.Thread(target=auction_timer, daemon=True).start()

    while True:
        conn, addr = server.accept()
        threading.Thread(
            target=handle_client, args=(conn, addr), daemon=True
        ).start()


if __name__ == "__main__":
    start_server()
