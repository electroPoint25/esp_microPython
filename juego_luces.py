from machine import Pin
import time
import random

# Definición de pines de LEDs
LED_1 = Pin(26, Pin.OUT)
LED_2 = Pin(18, Pin.OUT)
LED_3 = Pin(22, Pin.OUT)
LED_4 = Pin(23, Pin.OUT)
LED_5 = Pin(14, Pin.OUT)

# Lista con todos los LEDs
leds = [LED_1, LED_2, LED_3, LED_4, LED_5]

# Apagar todos los LEDs al inicio
for led in leds:
    led.off()

time.sleep(1)
print(" Sistema listo. Iniciando pruebas...")

# Bucle principal
while True:
    print("\n Prueba 1: Encendido individual de LEDs")
    # Encender cada LED individualmente
    for i in range(5):
        print("   Encendiendo LED", i + 1)
        leds[i].on()
        time.sleep(0.5)
        leds[i].off()
        time.sleep(0.2)
    
    print("\n Prueba 2: Carrera de LEDs")
    # Efecto carrera hacia adelante
    for i in range(5):
        leds[i].on()
        time.sleep(0.15)
        leds[i].off()
    
    # Carrera inversa
    for i in range(4, -1, -1):
        leds[i].on()
        time.sleep(0.15)
        leds[i].off()
    
    print("\n Prueba 3: Patrón binario")
    # Patrones binarios
    patrones = [
        [1,0,1,0,1],  # Patrón ajedrez
        [0,1,0,1,0],  # Patrón ajedrez inverso
        [1,1,1,1,1],  # Todos encendidos
        [1,0,0,0,1],  # Extremos
        [0,1,1,1,0],  # Centro
        [1,1,0,1,1]   # Sin centro
    ]
    
    for p in range(6):
        print("   Patrón", p + 1)
        for i in range(5):
            if patrones[p][i] == 1:
                leds[i].on()
            else:
                leds[i].off()
        time.sleep(0.8)
    
    # Apagar todos
    for led in leds:
        led.off()
    
    print("\n Prueba 4: Sin PWM ")
    print("   Efecto respiración no disponible sin PWM")
    time.sleep(0.5)
    
    print("\n Prueba 5: Aleatorio")
    for i in range(15):
        led_aleatorio = random.randint(0, 4)
        tiempo_aleatorio = random.randint(100, 300) / 1000
        
        leds[led_aleatorio].on()
        time.sleep(tiempo_aleatorio)
        leds[led_aleatorio].off()
        time.sleep(0.05)
    
    print("\n PRUEBA RÁPIDA - Todos los LEDs encendidos")
    for led in leds:
        led.on()
    time.sleep(2)
    for led in leds:
        led.off()
    print(" Prueba rápida completada")
    
    time.sleep(2)