import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button

# parametros
l=2.0
g=9.80
omega_t=7.292e-5 *5000 # rad/s
phi=np.radians(-12.0464)  # Lima aprox

dt=1/60
velocidad=10.0


# Estado inicial
x=0.0
y=0.0
vx=1.2
vy=0.5

# trayectoria
trail_x=[]
trail_y=[]


# Figura
fig, ax=plt.subplots()
plt.subplots_adjust(bottom=0.3)

ax.set_xlim(-1.2, 1.2)
ax.set_ylim(-1.2, 1.2)

line,=ax.plot([], [], 'o-', lw=2)
trail,=ax.plot([],[],'-',lw=1,alpha=0.6) # se guarda trayectoria

# Texto de variables
text=ax.text(-1.1, 1.0, '', fontsize=10)


# Función de actualización
def update(frame):
    global x, y, vx, vy, dt, velocidad, trail_x, trail_y    

    for _ in range(int(velocidad)):
        ax_val=-(g/l)*x+2*omega_t*np.sin(phi)*vy
        ay_val=-(g/l)*y-2*omega_t*np.sin(phi)*vx

        vx+=ax_val*dt
        vy+=ay_val*dt

        x+=vx*dt
        y+=vy*dt

    trail_x.append(x)
    trail_y.append(y)

    if len(trail_x)>20000:
        trail_x.pop(0)
        trail_y.pop(0)
    
    line.set_data([0, x], [0, y])
    trail.set_data(trail_x, trail_y)

    text.set_text(
        f"Posicion: ({x:.3f}, {y:.3f})\n"
        f"Velocidad: ({vx:.3f}, {vy:.3f})\n"
        f"Aceleracion: ({ax_val:.3f}, {ay_val:.3f})"
    )

    return line, trail, text


# Botones
ax_speed_up=plt.axes([0.1, 0.1, 0.2, 0.075])
ax_speed_down=plt.axes([0.4, 0.1, 0.2, 0.075])
ax_reset=plt.axes([0.7, 0.1, 0.2, 0.075])

acelerar=Button(ax_speed_up, 'Acelerar')
desacelerar=Button(ax_speed_down, 'Desacelerar')
reiniciar=Button(ax_reset, 'Reiniciar')

def acelera(event):
    global velocidad
    velocidad *= 2

def desacelera(event):
    global velocidad
    velocidad = max(1, velocidad / 2)

def reinicia(event):
    global x, y, vx, vy
    x, y = 0.5, 0.0
    vx, vy = 0.0, 0.5
    trail_x.clear()
    trail_y.clear()

acelerar.on_clicked(acelera)
desacelerar.on_clicked(desacelera)
reiniciar.on_clicked(reinicia)


# Animación
ani = FuncAnimation(fig, update, interval=dt*1000)

plt.show()
