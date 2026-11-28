import serial

ser = serial.Serial('COM6',9600,timeout=1)

print("COM6 OPENED")

ser.close()