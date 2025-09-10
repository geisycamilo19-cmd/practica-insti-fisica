print ("Geisy Camilo #4 5toc")
print ("Crea una interfaz grÃ¡fica de usuario (GUI) utilizando Tkinter en Python, en el cual el user puede convertir valores entre diferentes unidades de longitud. (Kilometro, Metro, Centimetro, Milla, Pulgada, Pies). Se deben mostrar todas las info, segÃºn de donde el user ponga la info.")

import tkinter as tk
from tkinter import messagebox


#aqui se crea la funcion para calcular de km a las otras unidades
def km ():
    num = entrada.get()
    num= float(num)
   
#aqui se hacen condiciones para errores
    if num == "":
        messagebox.showerror("Error", "Debias ingresar un valor numerico")
        return
    else:
        try:
            numero = float(num)
        except:
            messagebox.showerror("Error", "Entrada invalida, ingrese solo numeros")
            return

#aqui se hacen las formulas
        km_m=num*1000
        km_cm= num*100000
        km_mi=num*0,621372
        km_pul=num*39370.1 
        km_pi=num*3280.84
   
#aqui concatena el valor inicial con el mensaje y el resultado y se cambian las variables a str
        mensaje = str(numero) + " kilometros en otras longitudes es:" + "\n" + str(km_m) + " metros" + "\n" + str(km_cm) + " centimetros" + "\n" + str(km_mi) + " millas" + "\n" + str(km_pul) + " pulgadas" + "\n" + str(km_pi) + " pies"
        messagebox.showinfo("Resultados", mensaje)      


#aqui se crea la funcion para calcular de metro a las otras unidades
def metro ():
    num = entrada.get()
    num= float(num)
   
#aqui se hacen condiciones para errores
    if num == "":
        messagebox.showerror("Error", "Debe ingresar un valor numerico")
        return
    else:
        try:
            numero = float(num)
        except:
            messagebox.showerror("Error", "Entrada invalida, ingrese solo numeros")
            return
       
#aqui se hacen las conversiones

        m_km=num/1000
        m_cm= num*100
        m_mi=num*0.00062137119
        m_pul=num*39.37
        m_pies= num*3.28084
        
#aqui concatena el valor inicial con el mensaje y el resultado y se cambian las variables a str
        mensaje = str(numero) + " metros en otras longitudes es:" + "\n" + str(m_km) + " kilometros" + "\n" + str(m_cm) + " centimetros" + "\n" + str(m_mi) + " millas" + "\n" + str(m_pul) + " pulgadas"  + "\n" + str(m_pies) + " pies"
        messagebox.showinfo("Resultados", mensaje)


#aqui se crea la funcion para calcular de centimetros a las otras unidades
def cm ():
    num = entrada.get()
    num= float(num)

#aqui se hacen condiciones para errores
    if num == "":
        messagebox.showerror("Error", "Debe ingresar un valor numerico")
        return
    else:
        try:
            numero = float(num)
        except:
            messagebox.showerror("Error", "Entrada invalida, ingrese solo numeros")
            return

#aqui se hacen las conversiones
        cm_km=num/100000
        cm_m= num/100
        cm_mi=num*6.21371
        cm_pul=num/2.45
        cm_pies=num/30.48
        
#aqui concatena el valor inicial con el mensaje y el resultado y se cambian las variables a str
        mensaje = str(numero) + " centimetros en otras longitudes es:" + "\n" + str(cm_km) + " kilometros" + "\n" + str(cm_m) + " metros" + "\n" + str(cm_mi) + " millas" + "\n" + str(cm_pul) + " pulgadas" + "\n" + str(cm_pies) + " pies" 
        messagebox.showinfo("Resultados", mensaje)             


#aqui se crea la funcion para calcular de milla a las otras unidades
def milla ():
    num = entrada.get()
    num= float(num)
   
#aqui se hacen condiciones para errores
    if num == "":
        messagebox.showerror("Error", "Debe ingresar un valor numerico")
        return
    else:
        try:
            numero = float(num)
        except:
            messagebox.showerror("Error", "Entrada invalida, ingrese solo numeros")
            return
#aqui se hacen las conversiones
        mi_km=num*1.609344
        mi_m= num*1.609344
        mi_cm=num*160,934.4
        mi_pul=num* 63,360
        mi_pies=num*5280
   
#aqui concatena el valor inicial con el mensaje y el resultado y se cambian las variables a str

        mensaje = str(numero) + " millas en otras longitudes es:" + "\n" + str(mi_km) + " kilometros" + "\n" + str(mi_m) + " metros" + "\n" + str(mi_cm) + " centimetros" + "\n" + str(mi_pul) + " pulgadas" + "\n" + str(mi_pies) + " pies" 
        messagebox.showinfo("Resultados", mensaje)          
    

#aqui se crea la funcion para calcular de pulgada a las otras unidades  
def pulgada ():
    num = entrada.get()
    num= float(num)
   
#aqui se hacen condiciones para errores
    if num == "":
        messagebox.showerror("Error", "Debe ingresar un valor numerico")
        return
    else:
        try:
            numero = float(num)
        except:
            messagebox.showerror("Error", "Entrada invalida, ingrese solo numeros")
            return
#aqui se hacen las conversiones
        p_km=num*0.0000254
        p_m= num*0.0254
        p_cm=num*160,934.4
        p_mi=num*1.609344
        p_pies=num*0.3048
   
#aqui concatena el valor inicial con el mensaje y el resultado y se cambian las variables a str    
        mensaje = str(numero) + " pulgadas en otras longitudes es:" + "\n" + str(p_km) + " kilometros" + "\n" + str(p_m) + " metros" + "\n" + str(p_cm) + " centimetros" + "\n" + str(p_mi) + " millas" + "\n" + str(p_pies) + " pies" 
        messagebox.showinfo("Resultados", mensaje)          
  

#aqui se crea la funcion para calcular de pies a las otras unidades
def pies ():
    num = entrada.get()
    num= float(num)
   
#aqui se hacen condiciones para errores
    if num == "":
        messagebox.showerror("Error", "Debe ingresar un valor numerico")
        return
    else:
        try:
            numero = float(num)
        except:
            messagebox.showerror("Error", "Entrada invalida, ingrese solo numeros")
            return
#aqui se hacen las conversiones
        pi_km=num*0.0003048
        pi_m= num*0.3048
        pi_cm=num*30.48
        pi_mi=num/5280
        pi_pulgada=num*12
   
#aqui concatena el valor inicial con el mensaje y el resultado y se cambian las variables a str    
        mensaje = str(numero) + " pies en otras longitudes es:" + "\n" + str(pi_km) + " kilometros" + "\n" + str(pi_m) + " metros" + "\n" + str(pi_cm) + " centimetros" + "\n" + str(pi_mi) + " millas" + "\n" + str(pi_pulgada) + " pulgadas" 
        messagebox.showinfo("Resultados", mensaje)          

#se crea la ventana
ventana = tk.Tk()
ventana.title("Conversor de longitudes")
ventana.geometry("440x350")

#aqui se muestra el mandato
etiqueta2 = tk.Label(ventana, text="Aqui puedes convertir en distintas unidades de longitud", font=("Times New Roman", 12))
etiqueta2.pack(pady=14)

#aqui esta la entrada de longitud
entrada = tk.Entry(ventana, width=30, font=("Times New Roman", 12))
entrada.pack()

etiqueta2 = tk.Label(ventana, text="Selecciona la unidad de longitud inicial", font=("Times New Roman", 12))
etiqueta2.pack(pady=14)

#aqui se crean los botones
tk.Button(ventana, text="Kilometros", command=km, width=25).pack(pady=5)
tk.Button(ventana, text="Metros", command=metro, width=25).pack(pady=5)
tk.Button(ventana, text="Centimetros", command=cm, width=25).pack(pady=5)
tk.Button(ventana, text="Milla", command=milla, width=25).pack(pady=5)
tk.Button(ventana, text="Pulgada", command=pulgada, width=25).pack(pady=5)
tk.Button(ventana, text="Pies", command=pies, width=25).pack(pady=5)

#aqui se inicia el programa
ventana.mainloop()
