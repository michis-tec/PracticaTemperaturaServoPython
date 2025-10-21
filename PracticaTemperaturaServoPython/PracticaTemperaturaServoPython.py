import tkinter as tk
from tkinter import messagebox
import serial
import time
import threading

#
arduino_port = "COM7"
baud_rate = 9600
arduino = None

def conectar():
    global arduino
    try:
        arduino = serial.Serial(arduino_port, baud_rate)
        time.sleep(2)
        lbConection.config(text="Estado: Conectado", fg="green")
        messagebox.showinfo("Conexion", "Conexion establecida")
        start_reading()
    except serial.SerialException:
        messagebox.showerror("Error", "No se pudo conectar al arduino. Verifique")

#funcion para desconectar el arduino
def desconectar():
    global arduino
    if arduino and arduino.is_open:
        arduino.close
        lbConection.config(text="Estado desconectado", fg="red")
        messagebox.showinfo("Conexion", "Conexion terminada")
    else:
        messagebox.showwarning("Advertencia", "No hay conexion activa")

#enviar limite de temperatura
def enviar_limite():
    global arduino
    if arduino and arduino.is_open:
        try:
            limite = tbLimTemp.get()
            if limite.isdigit():
                arduino.write(f"{limite}\n".encode())
                messagebox.showinfo("Enviado", f"Limite de temperatura ({limite}C) enviado")
            else:
                messagebox.showerror("Error", "Ingrese un valor numerico para el limite.")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo enviar el limite: {e}")
    else:
        messagebox.showwarning("Advertencia", "Conectese al Arduino antes de enviar el limite.")


#leer datos desde el arduino
def read_from_arduino():
    global arduino
    while arduino and arduino.is_open:
        try:
            data = arduino.readline().decode().strip()
            if "Temperatura" in data:
                temp_value = data.split(":")[1].strip().split(" ")[0]
                lbTemp.config(text=f"{temp_value}C")
            time.sleep(1)
        except Exception as e:
            print(f"Error Leyendo datos: {e}")
            break

#iniciar lectura en un hilo separado
def start_reading():
    thread = threading.Thread(target=read_from_arduino)
    thread.daemon = True
    thread.start()

#conf de interfaz grafica
root = tk.Tk()
root.title("Interfaz de monitoreo de temperatura")
root.geometry("300x350")

#label titlo de temperatura
lbTitleTemp = tk.Label(root, text="Temperatura actual", font=("Arial", 12))
lbTitleTemp.pack(pady=10)

#label que muestra temperatura
lbTemp = tk.Label(root, text="-- C", font=("Arial", 24))
lbTemp.pack()

#lBabel de estado de conexion
lbConection = tk.Label(root, text="Estado: Desconectado", fg="red", font=("Arial", 10))
lbConection.pack(pady=5)

# Entrada para el límite de temperatura
lbLimitTemp = tk.Label(root, text="Limite de Temperatura:")
lbLimitTemp.pack(pady=5)
tbLimTemp = tk.Entry(root, width=10)
tbLimTemp.pack(pady=5)

# Boton para enviar el limite de temperatura
btnEnviar = tk.Button(root, text="Enviar Limite", command=enviar_limite, font=("Arial", 10))
btnEnviar.pack(pady=5)

#boton para conectar
btnconectar = tk.Button(root, text="Conectar", command=conectar, font=("Arial", 10))
btnconectar.pack(pady=5)

#boton para desconectar
btnDesconectar = tk.Button(root, text="Desconectar", command=desconectar, font=("Arial", 10))
btnDesconectar.pack(pady=5)

# Ejecuta la interfaz
root.mainloop()