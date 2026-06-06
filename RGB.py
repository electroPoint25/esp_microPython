# Prueba LED RGB en MicroPython
from machine import Pin
import time

# Configurar pines
led_r = Pin(5, Pin.OUT)   # Rojo
led_g = Pin(16, Pin.OUT)  # Verde
led_b = Pin(17, Pin.OUT)  # Azul

def set_color(r, g, b):
    """Enciende/apaga colores RGB (1=encendido, 0=apagado)"""
    led_r.value(r)
    led_g.value(g)
    led_b.value(b)

def prueba_rgb():
    print("Probando LED RGB...")
    
    # Rojo
    set_color(1, 0, 0)
    print("Rojo")
    time.sleep(1)
    
    # Verde
    set_color(0, 1, 0)
    print("Verde")
    time.sleep(1)
    
    # Azul
    set_color(0, 0, 1)
    print("Azul")
    time.sleep(1)
    
    # Amarillo (Rojo + Verde)
    set_color(1, 1, 0)
    print("Amarillo")
    time.sleep(1)
    
    # Cian (Verde + Azul)
    set_color(0, 1, 1)
    print("Cian")
    time.sleep(1)
    
    # Magenta (Rojo + Azul)
    set_color(1, 0, 1)
    print("Magenta")
    time.sleep(1)
    
    # Blanco (Rojo + Verde + Azul)
    set_color(1, 1, 1)
    print("Blanco")
    time.sleep(1)
    
    # Apagar todo
    set_color(0, 0, 0)
    print("Apagado")

# Ejecutar prueba
while 1:
	prueba_rgb()