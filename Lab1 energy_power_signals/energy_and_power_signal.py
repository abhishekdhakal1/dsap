# Energy and Power Signals
# This notebook analyzes discrete-time signals using finite symmetric windows. It also plots every assignment signal and its energy and power trends.


import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("plots", exist_ok=True)

def energy_and_power(signal, N):
    n = np.arange(-N, N + 1)
    x = signal(n)
    EN = np.sum(np.abs(x) ** 2)
    PN = EN / (2 * N + 1)
    return n, x, EN, PN

def plot_trends(name, signal, Nmax=100):
    Ns = np.arange(1, Nmax + 1)
    ENs, PNs = [], []
    for N in Ns:
        _, _, EN, PN = energy_and_power(signal, N)
        ENs.append(EN)
        PNs.append(PN)

    n, x, EN, PN = energy_and_power(signal, 20)
    fig, ax = plt.subplots(3, 1, figsize=(8, 8), constrained_layout=True)
    ax[0].stem(n, np.abs(x) if np.iscomplexobj(x) else x, basefmt=" ")
    ax[0].set(title=f"{name}", xlabel="n", ylabel="x[n]")
    ax[0].grid(True, alpha=0.3)
    ax[1].plot(Ns, ENs)
    ax[1].set(title="Energy versus window size", xlabel="N", ylabel="E_N")
    ax[1].grid(True, alpha=0.3)
    ax[2].plot(Ns, PNs)
    ax[2].set(title="Power versus window size", xlabel="N", ylabel="P_N")
    ax[2].grid(True, alpha=0.3)
    fig.savefig(f"plots/{name.replace(' ', '_').replace('/', '_')}.png", dpi=200)
    plt.show()
    print(f"Final window: N={Nmax}, E_N={ENs[-1]:.6g}, P_N={PNs[-1]:.6g}")


# Assignment 1: Finite sequence
# The sequence is tested once and then repeated periodically.


def finite_sequence(n):
    return np.array([1.0 if i in (0, 1) else 0.0 for i in n])

def periodic_sequence(n):
    return np.array([1.0 if i % 4 in (0, 1) else 0.0 for i in n])

plot_trends("Finite Sequence", finite_sequence)
plot_trends("Periodic Finite Sequence", periodic_sequence)

N = 10000
_, _, EN, PN = energy_and_power(finite_sequence, N)
print("Finite sequence:", EN, PN)
_, _, EN, PN = energy_and_power(periodic_sequence, N)
print("Periodic sequence:", EN, PN)


# Assignment 2: Unit step


def unit_step(n):
    return (n >= 0).astype(float)

plot_trends("Unit Step", unit_step)


# Assignment 3: Unit impulse


def unit_impulse(n):
    return (n == 0).astype(float)

plot_trends("Unit Impulse", unit_impulse)


# Assignment 4: Periodic complex exponential


def periodic_complex(n):
    return np.exp(1j * (n * np.pi / 4 + 7 * np.pi / 4))

n = np.arange(-20, 21)
x = periodic_complex(n)
plt.figure(figsize=(8, 7))
for i, (part, title) in enumerate([(x.real, "Real part"), (x.imag, "Imaginary part"), (np.abs(x), "Magnitude")], 1):
    plt.subplot(3, 1, i)
    plt.stem(n, part, basefmt=" ")
    plt.title(title)
    plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("plots/Periodic_Complex_Exponential.png", dpi=200)
plt.show()
plot_trends("Periodic Complex Energy and Power", periodic_complex)


# Assignment 5: Non-periodic complex exponential


def nonperiodic_complex(n):
    return np.exp(1j * n)

n = np.arange(-20, 21)
x = nonperiodic_complex(n)
plt.figure(figsize=(8, 7))
for i, (part, title) in enumerate([(x.real, "Real part"), (x.imag, "Imaginary part"), (np.abs(x), "Magnitude")], 1):
    plt.subplot(3, 1, i)
    plt.stem(n, part, basefmt=" ")
    plt.title(title)
    plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("plots/Nonperiodic_Complex_Exponential.png", dpi=200)
plt.show()
plot_trends("Nonperiodic Complex Energy and Power", nonperiodic_complex)


# Cosine parameter studies


def periodic_cosine(n):
    return np.cos(n * np.pi / 4)

def nonperiodic_cosine(n):
    return np.cos(n)

plot_trends("Periodic Cosine", periodic_cosine)
plot_trends("Nonperiodic Cosine", nonperiodic_cosine)

N = 10000
print("Periodic cosine:", energy_and_power(periodic_cosine, N)[2:])
print("Non-periodic cosine:", energy_and_power(nonperiodic_cosine, N)[2:])


# Amplitude, frequency, and phase studies


N = 10000
n = np.arange(-N, N + 1)
amplitudes = (0.5, 1, 2, 3)

for A in amplitudes:
    x = A * np.cos(n * np.pi / 4)
    PN = np.sum(np.abs(x) ** 2) / (2 * N + 1)
    print(f"A={A}: numerical P_N={PN:.6f}, theoretical A^2/2={A**2/2:.6f}")

for omega in (0.1, np.pi / 4):
    powers = []
    for Nsmall in (10, 100, 1000):
        ns = np.arange(-Nsmall, Nsmall + 1)
        x = np.cos(omega * ns)
        powers.append(np.sum(np.abs(x) ** 2) / (2 * Nsmall + 1))
    print(f"omega={omega:.4f}: P_10/P_100/P_1000={powers}")

fig, ax = plt.subplots(figsize=(8, 4))
ax.bar([str(A) for A in amplitudes], [A**2 / 2 for A in amplitudes])
ax.set(title="Sinusoidal power versus amplitude", xlabel="Amplitude A", ylabel="Theoretical power")
ax.grid(True, axis="y", alpha=0.3)
fig.savefig("plots/Amplitude_Power.png", dpi=200)
plt.show()

phases = (0, np.pi / 4, np.pi / 2)
print("Phase study at omega=pi:")
for phase in phases:
    x = np.cos(np.pi * n + phase)
    PN = np.sum(np.abs(x) ** 2) / (2 * N + 1)
    print(f"phi={phase:.4f}: P_N={PN:.6f}")


# Exponential parameter study


def exponential(a):
    def signal(n):
        x = np.zeros(len(n))
        x[n >= 0] = a ** n[n >= 0]
        return x
    return signal

for a in (0.5, 0.9, 0.99, 0.999, 1, 1.001, 1.2):
    _, _, EN, PN = energy_and_power(exponential(a), 10000)
    print(f"a={a}: E_10000={EN:.6g}, P_10000={PN:.6g}")


# Doubling-window test


signals = {
    "cos(n*pi/4)": periodic_cosine,
    "cos(n)": nonperiodic_cosine,
    "(0.5)^n u[n]": exponential(0.5),
    "(1.2)^n u[n]": exponential(1.2),
}

for name, signal in signals.items():
    print("\n", name)
    for N in (100, 200, 400, 800):
        _, _, EN, PN = energy_and_power(signal, N)
        print(f"N={N:4d}  E_N={EN:.6e}  P_N={PN:.6e}")