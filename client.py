import socket
import threading

SERVER_IP = "10.1.18.230"
PORT = 5000


def receive_messages(client):
    while True:
        try:
            data = client.recv(1024)
            if not data:
                break
            print(data.decode())
        except:
            break


def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((SERVER_IP, PORT))

    name = input("Enter your name: ")
    client.sendall(name.encode())

    print("\nConnected to auction server.")
    print("Auction Items:")
    print("  1 → Bike")
    print("  2 → Painting")
    print("  3 → Laptop")
    print("  4 → Watch")
    print("\nBid format: <item_id> <amount>")
    print("Example: 1 500\n")

    threading.Thread(
        target=receive_messages, args=(client,), daemon=True
    ).start()

    while True:
        msg = input()
        if msg.lower() == "exit":
            break
        client.sendall(msg.encode())

    client.close()


if __name__ == "__main__":
    start_client()
