import serial

def __run_serial(b):
    with serial.Serial(port="/dev/ttyUSB0", baudrate=115200) as matrix:
        matrix.write(b)

def power():
    with serial.Serial(port="/dev/ttyUSB0", baudrate=115200) as matrix:
        matrix.write(b"r power!")
        resp = matrix.read_until()
        if resp[7] == b"n":
            matrix.write(b"s power 0!")
        else:
            matrix.write(b"s power 1!")
        resp = b""
        while True:
            resp += matrix.read()
            if len(resp) >= 2 and resp[-2:] == b"FW":
                resp += matrix.read_until()

def vmix():
    __run_serial(b"s in 1 av out 1!")
    __run_serial(b"s in 1 av out 2!")
    __run_serial(b"s in 1 av out 3!")
    __run_serial(b"s in 1 av out 8!")

def apple():
    __run_serial(b"s in 3 av out 1!")
    __run_serial(b"s in 3 av out 2!")
    __run_serial(b"s in 3 av out 3!")
    __run_serial(b"s in 3 av out 8!")

def chrome():
    __run_serial(b"s in 5 av out 1!")
    __run_serial(b"s in 5 av out 2!")
    __run_serial(b"s in 5 av out 3!")
    __run_serial(b"s in 5 av out 8!")

def lukes_button():
    __run_serial(b"s in 2 av out 4!")

