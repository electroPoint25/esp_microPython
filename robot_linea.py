from machine import Pin, PWM
from time import sleep

# =================== DEFINICIÓN DE PINES ===================
# Sensores IR
sensor1 = Pin(13, Pin.IN)
sensor2 = Pin(4, Pin.IN)

# Motores L293D
motor1_in1 = Pin(15, Pin.OUT)   
motor1_in2 = Pin(32, Pin.OUT)    
velocidad_m1 = PWM(Pin(27),freq=1000)  
motor2_in1 = Pin(25, Pin.OUT)   
motor2_in2 = Pin(33, Pin.OUT) 
velocidad_m2 = PWM(Pin(12), freq=1000)  

# LED indicador
LED_INDICADOR = Pin(26, Pin.OUT)

# LED indicador encendido
LED_INDICADOR.on()

# Inicializar motores detenidos
motor1_in1.off()
motor1_in2.off()
velocidad_m1.duty(0)
motor2_in1.off()
motor2_in2.off()
velocidad_m2.duty(0)

print("Robot listo - Dinamarca 10°")
sleep(1)

# =================== BUCLE PRINCIPAL ===================
while True:
    # Leer sensores IR
    sensorIzq =sensor1.value()
    sensorDer = sensor2.value()
    
    # Lógica de seguimiento de línea
    if sensorIzq == 1 and sensorDer == 1:
        # AVANZAR
        motor1_in1.on()
        motor1_in2.off()
        motor2_in1.off()
        motor2_in2.on()
        velocidad_m1.duty(700)
        velocidad_m1.duty(700)
        print("AVANZAR")
        
    if sensorIzq == 1 and sensorDer == 0:
        # GIRAR DERECHA
        motor1_in1.on()
        motor1_in2.off()
        motor2_in1.off()
        motor2_in2.off()
        velocidad_m1.duty(500)
        velocidad_m2.duty(500)
        print("GIRAR DERECHA")
        
    if sensorIzq == 0 and sensorDer == 1:
        # GIRAR IZQUIERDA
        motor1_in1.off()
        motor1_in2.off()
        motor2_in1.off()
        motor2_in2.on()
        velocidad_m1.duty(500)
        velocidad_m2.duty(500)
        print("GIRAR IZQUIERDA")
        
    if sensorIzq == 0 and sensorDer == 0:
        # DETENER
        motor1_in1.off()
        motor1_in2.off()
        motor2_in1.off()
        motor2_in2.off()
        velocidad_m1.duty(0)
        velocidad_m2.duty(0)
        print("DETENER")
    
    sleep(0.05)  # Pequeña pausa para estabilidad