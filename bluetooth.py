from machine import Pin, PWM
import ubluetooth
import time

# ------------------------
# MOTORES
# ------------------------

# Motores L293D
motor1_in1 = Pin(15, Pin.OUT)   
motor1_in2 = Pin(32, Pin.OUT)    
velocidad_m1 = PWM(Pin(27),freq=1000)  
motor2_in1 = Pin(25, Pin.OUT)   
motor2_in2 = Pin(33, Pin.OUT) 
velocidad_m2 = PWM(Pin(12), freq=1000)

vi = 800
vf = 0
velocidad_m1.duty(vi)
velocidad_m2.duty(vi)

# ------------------------
# VARIABLE GLOBAL
# ------------------------

comando = ""

# -----------------------------
# PROTOCOLO DE COMUNICACIÓN BLE
# -----------------------------

ble = ubluetooth.BLE()
ble.active(True)

def evento(event, data):
    global comando

    if event == 3:
        buffer = ble.gatts_read(rx)
        comando = buffer.decode().strip()

UART_UUID = ubluetooth.UUID( "6E400001-B5A3-F393-E0A9-E50E24DCCA9E")

UART_TX = ( ubluetooth.UUID("6E400003-B5A3-F393-E0A9-E50E24DCCA9E" ), ubluetooth.FLAG_NOTIFY)

UART_RX = ( ubluetooth.UUID("6E400002-B5A3-F393-E0A9-E50E24DCCA9E" ), ubluetooth.FLAG_WRITE)

UART_SERVICE = (UART_UUID,( UART_TX, UART_RX ))

((tx, rx),) = ble.gatts_register_services((UART_SERVICE,))

ble.irq(evento)

# ------------------------
# PUBLICIDAD BLE
# ------------------------

nombre = "RobotESP32"

payload = bytearray()

payload += bytearray((2, 0x01, 0x06))
payload += bytearray((len(nombre) + 1, 0x09))
payload += nombre.encode()

ble.gap_advertise(100, payload)

print("Esperando conexion")

# ------------------------
# BUCLE PRINCIPAL
# ------------------------

while True:

    if comando == "F":

        motor1_in1.on()
        motor1_in2.off()

        motor2_in1.off()
        motor2_in2.on()
        velocidad_m1.duty(vi)
        velocidad_m2.duty(vi)

        print("Avanzar")

        comando = ""

    elif comando == "B":

        motor1_in1.off()
        motor1_in2.on()

        motor2_in1.on()
        motor2_in2.off()
        velocidad_m1.duty(vi)
        velocidad_m2.duty(vi)

        print("Retroceder")

        comando = ""

    elif comando == "L":

        motor1_in1.off()
        motor1_in2.off()

        motor2_in1.off()
        motor2_in2.on()
        velocidad_m1.duty(vi)
        velocidad_m2.duty(vi)
        print("Izquierda")

        comando = ""

    elif comando == "R":

        motor1_in1.on()
        motor1_in2.off()

        motor2_in1.off()
        motor2_in2.off()
        velocidad_m1.duty(vi)
        velocidad_m2.duty(vi)
        print("Derecha")

        comando = ""

    elif comando == "S":

        motor1_in1.off()
        motor1_in2.off()

        motor2_in1.off()
        motor2_in2.off()
        velocidad_m1.duty(vi)
        velocidad_m2.duty(vi)
        print("Detener")

        comando = ""

    time.sleep_ms(50)