#RK4
#Q'' = -asinQ
#Q' = w
#w' = -asinQ

import numpy as np
import matplotlib.pyplot as plt
sin = np.sin
cos = np.cos
pi = np.pi
sqrt = np.sqrt

t_start = 0
t_end = 4
h = 0.001
N = int((t_end-t_start)/h)

t = np.zeros(N+1)
Q = np.zeros(N+1)
w = np.zeros(N+1)
Q_approx = []
w_approx = []

g = 9.81
R = 1
a = g/R

t[0] = t_start
Q[0] = pi/3
w[0] = 0

for i in range(N):
    ti = t[i]
    Qi = Q[i]
    wi = w[i]

    dQdt = wi
    dwdt = -a*sin(Qi)

    t1 = ti + 0.5*h
    Q1 = Qi + 0.5*h*dQdt
    w1 = wi + 0.5*h*dwdt

    dQdt1 = w1
    dwdt1 = -a*sin(Q1)

    t2 = t1
    Q2 = Qi + 0.5*h*dQdt1
    w2 = wi + 0.5*h*dwdt1

    dQdt2 = w2
    dwdt2 = -a*sin(Q2)

    t3 = ti + h
    Q3 = Qi + h*dQdt2
    w3 = wi + h*dwdt2

    dQdt3 = w3
    dwdt3 = -a*sin(Q3)

    t[i+1] = ti + h
    Q[i+1] = Qi + (h/6)*(dQdt + 2*dQdt1 + 2*dQdt2 + dQdt3)
    w[i+1] = wi + (h/6)*(dwdt + 2*dwdt1 + 2*dwdt2 + dwdt3)

def small_angle_approx(t):
    p = Q[0]*cos(sqrt(a)*t)
    return p

for i in t:
    Q_approx.append(small_angle_approx(i))

def approx_angular_vel(t):
    b = (-1)*Q[0]*sqrt(a)*sin(sqrt(a)*t)
    return b 

for i in t:
    w_approx.append(approx_angular_vel(i))

def plot_solution():
    plt.plot(t,Q, label = 'Numerical Solution (RK4)', color = 'blue')
    plt.plot(t, Q_approx, label = 'Small Angle Approximation', color = 'red')
    plt.ylabel("Angular Displacement (rad)")
    plt.xlabel("Time (s)")
    plt.legend()
    plt.grid()
    plt.show()

def plot_phase_space():
    plt.plot(Q_approx,w_approx, label = "False Phase Space", color = 'red')
    plt.plot(Q,w, label = 'True Phase Space', color = 'blue')
    plt.xlabel('Angular Displacement (rad)')
    plt.ylabel('Angular Velocity (rad/s)')
    plt.legend()
    plt.grid()
    plt.axis('equal')
    plt.show()

plot_solution()
plot_phase_space()
