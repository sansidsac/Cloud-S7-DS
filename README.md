# Cloud Computing Lab - Semester 7

This repository contains practical implementations and exercises for the **Cloud Computing Lab** course in Semester 7.

## 📁 Repository Contents

### 1. Socket Programming (TCP/UDP)

#### TCP Communication
- **`server.py`** - Basic TCP server implementation
- **`client.py`** - Basic TCP client implementation
- Demonstrates connection-oriented communication with reliable data transfer

#### UDP Communication
- **`serverUDP.py`** - Basic UDP server implementation
- **`clientUDP.py`** - Basic UDP client implementation
- Demonstrates connectionless communication with message-based protocol

#### Fixed Response UDP Protocol
- **`fixedResponseServerUDP.py`** - UDP server with command-based responses
- **`fixedResponseClientUDP.py`** - UDP client for command protocol
- **Commands:**
  - `HELLO` → Server responds "Hello client"
  - `DATE` → Server responds with current date
  - `TIME` → Server responds with current time
  - `CLOSE` → Server responds "Goodbye" and closes connection

### 2. Multi-threaded Chat Application

#### Chat Server & Client (GUI)
- **`chatServer.py`** - Multi-threaded TCP chat server
  - Handles multiple clients simultaneously
  - Broadcasts messages to all connected clients
  - Thread-safe client management
  - Graceful shutdown with Ctrl+C
- **`chatClient.py`** - GUI-based chat client using Tkinter
  - User-friendly graphical interface
  - Real-time message display
  - Username-based identification

### 3. Apache Spark / PySpark

#### Word Count Applications
- **`wordCount.py`** - Word frequency counter using PySpark
  - Reads text from `input.txt`
  - Counts occurrences of each word
  - Displays results sorted by frequency
  
- **`distinctWordCount.py`** - Distinct word counter using PySpark
  - Calculates the total number of unique words in a file
  - Demonstrates DataFrame operations and transformations

#### Input Data
- **`input.txt`** - Sample text file for Spark processing

## 🚀 Getting Started

### Prerequisites
```bash
# Python 3.12 or higher
python --version

# Install PySpark (for Spark programs)
pip install pyspark
```

### Running the Programs

#### TCP Server-Client
```powershell
# Terminal 1 - Start TCP Server
python3 server.py

# Terminal 2 - Start TCP Client
python3 client.py
```

#### UDP Server-Client
```powershell
# Terminal 1 - Start UDP Server
python3 serverUDP.py

# Terminal 2 - Start UDP Client
python3 clientUDP.py
```

#### Fixed Response UDP
```powershell
# Terminal 1 - Start Server
python3 fixedResponseServerUDP.py

# Terminal 2 - Start Client
python3 fixedResponseClientUDP.py
# Try commands: HELLO, DATE, TIME, CLOSE
```

#### Multi-user Chat
```powershell
# Terminal 1 - Start Chat Server
python3 chatServer.py

# Terminal 2, 3, ... - Start Multiple Clients
python3 chatClient.py
```

#### PySpark Word Count
```powershell
# Run word count
python3 wordCount.py

# Run distinct word count
python3 distinctWordCount.py
```

## 📚 Key Concepts Covered

- **Socket Programming**: TCP vs UDP protocols
- **Network Communication**: Client-server architecture
- **Concurrency**: Multi-threading for handling multiple connections
- **Message Broadcasting**: Distributing messages to multiple clients
- **Distributed Computing**: Apache Spark for big data processing
- **DataFrame Operations**: PySpark transformations and actions
- **GUI Development**: Tkinter-based user interfaces

## 🔧 Technical Details

### TCP vs UDP
- **TCP (Transmission Control Protocol)**
  - Connection-oriented
  - Reliable, ordered delivery
  - Uses `socket.SOCK_STREAM`
  
- **UDP (User Datagram Protocol)**
  - Connectionless
  - Fast but unreliable
  - Uses `socket.SOCK_DGRAM`

### Chat Server Features
- Thread-safe dictionary for client management
- Broadcast function to relay messages
- Individual client handlers in separate threads
- Graceful connection cleanup
- Socket timeout for interruptible main loop

### PySpark Operations
- **DataFrames**: Structured data representation
- **Transformations**: `select`, `explode`, `split`, `distinct`
- **Actions**: `count`, `show`, `groupBy`
- **Functions**: Column operations from `pyspark.sql.functions`

## 📝 Notes

- All servers listen on `127.0.0.1` (localhost)
- Default ports: `65432` (UDP/TCP simple), `12345` (chat), `5000` (alternative)
- Use Ctrl+C to stop servers gracefully
- Chat server uses daemon threads for automatic cleanup

---

*Last updated: October 2025*
