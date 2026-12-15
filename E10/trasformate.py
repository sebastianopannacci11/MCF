import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import optimize, fft

def funzione(f, A, beta):
    return A / (f ** beta)

def funzione_log(log_f, log_A, beta):
    return log_A - beta * log_f

def rumore(beta):
    if abs(beta) < 0.25:
        return "Rumore bianco (beta ~ 0)"
    elif abs(beta - 1) < 0.25:
        return "Rumore rosa (beta ~ 1)"
    elif abs(beta - 2) < 0.25:
        return "Rumore rosso (browniano) (beta ~ 2)"
    else:
        return f"Rumore a legge di potenza (beta = {beta:.2f})"

data_sample1 = "https://raw.githubusercontent.com/s-germani/metodi-computazionali-fisica-2025/refs/heads/main/dati/trasformate_fourier/data_sample1.csv"
data_sample2 = "https://raw.githubusercontent.com/s-germani/metodi-computazionali-fisica-2025/refs/heads/main/dati/trasformate_fourier/data_sample2.csv"
data_sample3 = "https://raw.githubusercontent.com/s-germani/metodi-computazionali-fisica-2025/refs/heads/main/dati/trasformate_fourier/data_sample3.csv"

data1 = pd.read_csv(data_sample1)
data2 = pd.read_csv(data_sample2)
data3 = pd.read_csv(data_sample3)

# Grafico dei tre segnali di ingresso

x1 = data1['time']
y1 = data1['meas']

x2 = data2['time']
y2 = data2['meas']

x3 = data3['time']
y3 = data3['meas']

fig, axes = plt.subplots(3, 1, figsize=(20, 10), sharex=True)

axes[0].plot(x1, y1, label='sample1', color='blue')
axes[1].plot(x2, y2, label='sample2', color='orangered')
axes[2].plot(x3, y3, label='sample3', color='darkgreen')

# Formattazione grafico
axes[0].set_xlabel('Tempo', fontweight='bold', fontsize=14)
axes[0].set_ylabel('Misure', fontweight='bold', fontsize=14)
axes[0].set_title('Tre segnali in ingresso', fontweight='bold', fontsize=16)
axes[0].legend()
axes[0].grid(True, alpha=0.3)

axes[1].set_xlabel('Tempo', fontweight='bold', fontsize=14)
axes[1].set_ylabel('Misure', fontweight='bold', fontsize=14)
axes[1].set_title('Tre segnali in ingresso', fontweight='bold', fontsize=16)
axes[1].legend()
axes[1].grid(True, alpha=0.3)

axes[2].set_xlabel('Tempo', fontweight='bold', fontsize=14)
axes[2].set_ylabel('Misure', fontweight='bold', fontsize=14)
axes[2].set_title('Tre segnali in ingresso', fontweight='bold', fontsize=16)
axes[2].legend()
axes[2].grid(True, alpha=0.3)

plt.tight_layout()

# Mostro il grafico
plt.show()

# Trasformata di Fourier dei tre segnali
fourier1 = fft.rfft(y1)
fourier2 = fft.rfft(y2)
fourier3 = fft.rfft(y3)

# Intervalli di campionamento
dt1 = x1[1] - x1[0] 
dt2 = x2[1] - x2[0] 
dt3 = x3[1] - x3[0] 

frequenze1 = fft.rfftfreq(len(y1), d = dt1)
frequenze2 = fft.rfftfreq(len(y2), d = dt2)
frequenze3 = fft.rfftfreq(len(y3), d = dt3)

spettro1 = (np.abs(fourier1) / len(y1))**2
spettro2 = (np.abs(fourier2) / len(y2))**2
spettro3 = (np.abs(fourier3) / len(y3))**2

# Maschere per selezionare le frequenze positive
mask1 = frequenze1 > 0
mask2 = frequenze2 > 0
mask3 = frequenze3 > 0

# Grafico delle trasformate di Fourier dei tre segnali

fig, axes = plt.subplots(3, 1, figsize=(20, 10), sharex=True)

axes[0].plot(frequenze1[mask1], spettro1[mask1], color='blue', label='Spettro sample1')
axes[1].plot(frequenze2[mask2], spettro2[mask2], color='orangered', label='Spettro sample2')
axes[2].plot(frequenze3[mask3], spettro3[mask3], color='darkgreen', label='Spettro sample3')

# Formattazione grafico
axes[0].set_title('Trasformata di Fourier di sample1', fontweight='bold', fontsize=14)
axes[0].set_ylabel('Spettro', fontweight='bold', fontsize=12)
axes[0].set_yscale('log')
axes[0].grid(True, alpha=0.3)
axes[0].legend(loc='upper right')

axes[1].set_title('Trasformata di Fourier di sample2', fontweight='bold', fontsize=14)
axes[1].set_ylabel('Spettro', fontweight='bold', fontsize=12)
axes[1].set_yscale('log')
axes[1].grid(True, alpha=0.3)
axes[1].legend(loc='upper right')

axes[2].set_title('Trasformata di Fourier di sample3', fontweight='bold', fontsize=14)
axes[2].set_xlabel('Frequenza', fontweight='bold', fontsize=12)
axes[2].set_ylabel('Spettro', fontweight='bold', fontsize=12)
axes[2].set_yscale('log')
axes[2].set_xscale('log')
axes[2].grid(True, alpha=0.3)
axes[2].legend(loc='upper right')

plt.tight_layout()

# Mostro il grafico
plt.show()

# Fit dei dati con la funzione A / f^beta in scala log-log

parametri1, covarianza1 = optimize.curve_fit(funzione_log, np.log10(frequenze1[mask1]), np.log10(spettro1[mask1]), p0=[0, 1])
parametri2, covarianza2 = optimize.curve_fit(funzione_log, np.log10(frequenze2[mask2]), np.log10(spettro2[mask2]), p0=[0, 1])
parametri3, covarianza3 = optimize.curve_fit(funzione_log, np.log10(frequenze3[mask3]), np.log10(spettro3[mask3]), p0=[0, 1])

A1, beta1 = 10**parametri1[0], parametri1[1]
A2, beta2 = 10**parametri2[0], parametri2[1]
A3, beta3 = 10**parametri3[0], parametri3[1]

err_A1 = A1 * np.log(10) * np.sqrt(covarianza1[0][0])
err_A2 = A2 * np.log(10) * np.sqrt(covarianza2[0][0])
err_A3 = A3 * np.log(10) * np.sqrt(covarianza3[0][0])

err_beta1 = np.sqrt(covarianza1[1][1])
err_beta2 = np.sqrt(covarianza2[1][1])
err_beta3 = np.sqrt(covarianza3[1][1])

print(f"Parametri di fit per sample 1: A = {A1:.4e} \u00b1 {err_A1:.4e}, beta = {beta1:.4f} \u00b1 {err_beta1:.4f}")
print(f"Parametri di fit per sample 2: A = {A2:.4e} \u00b1 {err_A2:.4e}, beta = {beta2:.4f} \u00b1 {err_beta2:.4f}")
print(f"Parametri di fit per sample 3: A = {A3:.4e} \u00b1 {err_A3:.4e}, beta = {beta3:.4f} \u00b1 {err_beta3:.4f}")

# Classificazione dei rumori in base al parametro beta
print("\nClassificazione dei rumori:")
print(f"sample 1: {rumore(beta1)}")
print(f"sample 2: {rumore(beta2)}")
print(f"sample 3: {rumore(beta3)}")

# Grafico dei dati e dei fit
fig, axes = plt.subplots(3, 1, figsize=(20, 10), sharex=True)

axes[0].plot(frequenze1[mask1], spettro1[mask1], color='blue', alpha=0.7, label='Spettro sample1')
axes[0].plot(frequenze1[mask1], funzione(frequenze1[mask1], A1, beta1), color='black', linestyle='--', linewidth=2,
             label=rf'Fit: $\beta = {beta1:.2f} \pm {err_beta1:.2f}$')

axes[1].plot(frequenze2[mask2], spettro2[mask2], color='orangered', alpha=0.7, label='Spettro sample2')
axes[1].plot(frequenze2[mask2], funzione(frequenze2[mask2], A2, beta2), color='black', linestyle='--', linewidth=2,
             label=rf'Fit: $\beta = {beta2:.2f} \pm {err_beta2:.2f}$')

axes[2].plot(frequenze3[mask3], spettro3[mask3], color='darkgreen', alpha=0.7, label='Spettro sample3')
axes[2].plot(frequenze3[mask3], funzione(frequenze3[mask3], A3, beta3), color='black', linestyle='--', linewidth=2,
             label=rf'Fit: $\beta = {beta3:.2f} \pm {err_beta3:.2f}$')

# Formattazione grafico
axes[0].set_title('Trasformata di Fourier di sample1', fontweight='bold', fontsize=14)
axes[0].set_ylabel('Spettro', fontweight='bold', fontsize=12)
axes[0].set_yscale('log')
axes[0].grid(True, alpha=0.3)
axes[0].legend(loc='upper right')

axes[1].set_title('Trasformata di Fourier di sample2', fontweight='bold', fontsize=14)
axes[1].set_ylabel('Spettro', fontweight='bold', fontsize=12)
axes[1].set_yscale('log')
axes[1].grid(True, alpha=0.3)
axes[1].legend(loc='upper right')

axes[2].set_title('Trasformata di Fourier di sample3', fontweight='bold', fontsize=14)
axes[2].set_xlabel('Frequenza', fontweight='bold', fontsize=12)
axes[2].set_ylabel('Spettro', fontweight='bold', fontsize=12)
axes[2].set_yscale('log')
axes[2].set_xscale('log')
axes[2].grid(True, alpha=0.3)
axes[2].legend(loc='upper right')

plt.tight_layout()

# Mostro il grafico
plt.show()
