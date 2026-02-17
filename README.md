# Nonlinear Pendulum Dynamics: RK4 Integration Analysis

This project implements a numerical solution for the nonlinear simple pendulum equation using the **Runge-Kutta 4th Order (RK4)** method. It explores the deviation between the exact nonlinear dynamics and the standard small-angle approximation at large amplitudes ($\theta_0 = \pi/3$).

## Physical System
The system is governed by the nonlinear second-order differential equation:

$$\frac{d^2\theta}{dt^2} + \frac{g}{L}\sin(\theta) = 0$$

Unlike the linearized harmonic oscillator ($\sin\theta \approx \theta$), this simulation preserves the full nonlinear restoring force, revealing period elongation and anharmonicity at high energy levels.

## Numerical Methodology
The second-order ODE is reduced to a system of coupled first-order equations and solved using the RK4 algorithm, chosen for its $O(h^4)$ global error stability:

1.  $\frac{d\theta}{dt} = \omega$
2.  $\frac{d\omega}{dt} = -\frac{g}{L}\sin(\theta)$

## Visualization & Analysis
The simulation generates two critical plots:
* **Time-Domain Solution:** Contrasts the numerical solution (Blue) with the analytical small-angle approximation (Red), highlighting the phase drift caused by the nonlinearity.
* **Phase Space Trajectory:** Plots Angular Velocity ($\omega$) vs. Angular Displacement ($\theta$). It demonstrates the transition from the idealized circular orbit of a harmonic oscillator to the "eye-shaped" trajectory of the true pendulum.


## Dependencies
* Python 3.x
* NumPy
* Matplotlib

## Usage
Run the simulation to generate real-time plots:
```bash
python main.py