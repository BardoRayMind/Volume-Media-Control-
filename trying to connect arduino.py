# pip install pyserial
# pip install pycaw
import serial.tools.list_ports


ports = serial.tools.list_ports.comports()
serialInst = serial.Serial()
portsList = []


for one in ports:
    portsList.append(str(one))
    print(str(one))

com = input("Select Com Port for Arduino #: ")

for i in range(len(portsList)):
    if portsList[i].startswith("COM" + str(com)):
        use = "COM" + str(com)
        print(use)

serialInst.baudrate = 9600
serialInst.port = use
#serialInst.timeout = 1
#probably change the timout value to like 30 seconds or smt to make the arduino go to like low power or smt idk
serialInst.open()


while True:
        #command = input("Arduino Command (ON/OFF/exit): ")
        #serialInst.write(command.encode('utf-8'))


        readingValue = serialInst.readline().decode('utf-8', errors='replace').strip()
        if readingValue == "1":
            print("clockwise")

        elif readingValue == "-1":
            print("counterclockwise")
        elif readingValue == "0":
           print("stopped")
        else:
            print("ERROR")




        #if command == 'exit':
        #    exit()