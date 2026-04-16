# Online Auction Engine (Real-Time Bidding)

## Project Overview
This project implements a real-time online auction engine using TCP socket programming. The system allows multiple bidders to connect concurrently over a network and place bids on multiple auction items in real time. The auction server ensures fairness, consistency, and correctness by handling all bid processing centrally and authoritatively.

The project focuses on core Computer Networks concepts such as:
- Client–server architecture  
- Reliable communication using TCP  
- Concurrency  
- Synchronization  
- Failure handling  

---

## Key Features
- TCP-based client–server architecture  
- Multiple concurrent clients (bidders)  
- Real-time bid broadcasting to all clients  
- Multiple auction items with numeric IDs  
- Timer-based auction (3 minutes)  
- Server-side fairness and consistency checks  
- Graceful handling of client disconnects  
- Terminal-based output for clear demonstration of network behavior  

---

## Auction Items

| Item ID | Item Name |
|--------|----------|
| 1      | Bike     |
| 2      | Painting |
| 3      | Laptop   |
| 4      | Watch    |

---

## System Architecture

### Auction Server
- Listens for incoming TCP connections  
- Maintains auction state (items, bids, timers)  
- Processes bids sequentially to ensure fairness  
- Broadcasts bid updates to all connected clients  

### Client
- Connects to server using TCP  
- Registers bidder name once  
- Sends bid requests  
- Receives real-time updates from server  

---

## Technologies Used
- Programming Language: Python  
- Networking Protocol: TCP  
- Concurrency: Multithreading  
- Platform: Windows / Linux / macOS  

---

## Setup Instructions

### Prerequisites
- Python 3.x installed on all machines  
- All devices connected to the same Wi-Fi network  

---

## How to Run

### Step 1: Start the Server (Laptop 1)
```bash
python server.py
```
### step 2 : check ip address 
# Windows
ipconfig

# Linux / macOS
ifconfig

Example:

192.168.1.11

### Step 3: Run Clients (Laptop 2, Laptop 3, or same laptop)

Edit client.py:
```bash
SERVER_IP = "192.168.1.11"
```
Run:
```bash
python client.py
```
# Usage Instructions
- Enter bidder name when prompted
- Choose an item ID and bid amount

## Bid Format
<item_id> <amount>

Example:
1 500
- All clients receive real-time updates
- Auction automatically ends after 3 minutes
# Expected Output
## Server Terminal
- Client connections
- Accepted/rejected bids
- Auction results
## Client Terminals
- Bid updates from other clients
- Auction end results

# Conclusion
This project demonstrates a practical implementation of a real-time distributed system using TCP sockets. It highlights important Computer Networks concepts including concurrency, reliable communication, fairness, and synchronization in a multi-client environment.