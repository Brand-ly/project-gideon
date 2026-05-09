import serial
import time

port = "COM7"  # Update with your Arduino port
BAUD = 9600

arduino = serial.Serial(port, BAUD, timeout=1)
time.sleep(2)  # Wait for the connection to establish

print("Connected to Arduino on port", port)

while True:
    cmd = input("Enter 1 (ON), 0 (OFF), q (Quit): ")
    if cmd == 'q':
        break
    arduino.write(cmd.encode())

arduino.close()