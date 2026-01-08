import serial

def __run_serial(b):
    with serial.Serial(port="/dev/ttyUSB0", baudrate=115200) as matrix:
        matrix.write(b)

def power_toggle():
    with serial.Serial(port="/dev/ttyUSB0", baudrate=115200) as matrix:
        matrix.write(b"r power!")
        resp = matrix.read_until()
        letter = str(resp)[9]
        print(letter)
        if letter == "n":
            matrix.write(b"s power 0!")
            print("turning off")
        else:
            matrix.write(b"s power 1!")
            print("turingng on")

def power_on():
    __run_serial(b"s power 1!")

def power_off():
    __run_serial(b"s power 0!")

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

