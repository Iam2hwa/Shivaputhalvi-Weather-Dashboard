from flask import Flask, render_template, jsonify
import serial

app = Flask(__name__)

ser = None

def connect_arduino():
    global ser

    try:
        ser = serial.Serial('COM6',9600,timeout=1)
        print("Arduino Connected")
    except Exception as e:
        print(e)

connect_arduino()

sensor = {}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/data')
def data():

    global sensor

    if ser and ser.in_waiting:

        line = ser.readline().decode('utf-8').strip()

        print(line)

        values = line.split(',')

        if len(values) >= 8:

            sensor = {

    "ax": values[0],
    "ay": values[1],
    "az": values[2],

    "gx": values[3],
    "gy": values[4],
    "gz": values[5],

    "roll": values[6],
    "pitch": values[7]

}

    return jsonify(sensor)
if __name__ == "__main__":
    app.run(debug=False)