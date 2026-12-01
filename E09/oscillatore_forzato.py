import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate
import argparse

def seno(t, omega_f, F_0=2.0):
    """
    Calcola la forza sinusoidale applicata all'oscillatore in funzione del tempo.
    
    Parametri:
    t : float
        Tempo corrente
    omega_t : float
        Frequenza della forza esterna
    F_0 : float
        Ampiezza della forza esterna
    
    Ritorna:
    F : float
        Valore della forza al tempo t
    """
    return F_0 * np.sin(omega_f * t)

def somma_seni(t, omega_f, F_01=2.0, F_02=1.0, a=1, b=2):
    """
    Calcola la somma di n seni con frequenze multiple della frequenza fondamentale.
    
    Parametri:
    t : float
        Tempo corrente
    omega_f : float
        Frequenza fondamentale della forza esterna
    F_01 : float
        Ampiezza del primo termine
    F_02 : float
        Ampiezza del secondo termine
    m : int
        Fattore di moltiplicazione per la frequenza del primo termine
    n : int
        Fattore di moltiplicazione per la frequenza del secondo termine

    Ritorna:
    F : float
        Valore della forza al tempo t
    """
    return F_01 * np.sin(a * omega_f * t) + F_02 * np.sin(b * omega_f * t)

def coseno(t, omega_f, F_0=2.0):
    """
    Calcola la forza coseno applicata all'oscillatore in funzione del tempo.
    
    Parametri:
    t : float
        Tempo corrente
    omega_t : float
        Frequenza della forza esterna
    F_0 : float
        Ampiezza della forza esterna
    
    Ritorna:
    F : float
        Valore della forza al tempo t
    """
    return F_0 * np.cos(omega_f * t)

def somma_coseni(t, omega_f, F_01=2.0, F_02=1.0, a=1, b=2):
    """
    Calcola la somma di n coseni con frequenze multiple della frequenza fondamentale.
    
    Parametri:
    t : float
        Tempo corrente
    omega_f : float
        Frequenza fondamentale della forza esterna
    F_01 : float
        Ampiezza del primo termine
    F_02 : float
        Ampiezza del secondo termine
    m : int
        Fattore di moltiplicazione per la frequenza del primo termine
    n : int
        Fattore di moltiplicazione per la frequenza del secondo termine

    Ritorna:
    F : float
        Valore della forza al tempo t
    """
    return F_01 * np.cos(a * omega_f * t) + F_02 * np.cos(b * omega_f * t)

def impulso(t, F_0=2.0, t_0=5.0, sigma=0.05):
    """
    Calcola la forza impulso applicata all'oscillatore in funzione del tempo.
    
    Parametri:
    t : float
        Tempo corrente
    t_0 : float
        Tempo in cui l'impulso è centrato
    sigma : float
        Larghezza dell'impulso (deviazione standard della gaussiana)
    F_0 : float
        Ampiezza della forza esterna
    
    Ritorna:
    F : float
        Valore della forza al tempo t
    """
    return F_0 * np.exp(-((t - t_0) ** 2) / (2 * sigma ** 2)) # Impulso di durata 1 secondo

def gradino(t, F_0=2.0, t_1=2.0, t_2=8.0):
    """
    Calcola la forza gradino applicata all'oscillatore in funzione del tempo.
    
    Parametri:
    t : float
        Tempo corrente
    F_0 : float
        Ampiezza della forza esterna
    t_1 : float
        Tempo inizio gradino
    t_2 : float
        Tempo fine gradino

    Ritorna:
    F : float
        Valore della forza al tempo t
    """
    return F_0 * ((t >= t_1) & (t <= t_2))

def costante(t, F_0=2.0):
    """
    Calcola la forza costante applicata all'oscillatore in funzione del tempo.
    
    Parametri:
    t : float
        Tempo corrente
    F_0 : float
        Ampiezza della forza esterna
    
    Ritorna:
    F : float
        Valore della forza al tempo t (costante)
    """
    return np.full_like(t, F_0, dtype=float)

def esponenziale(t, tau, alpha=2, F_0=2.0):
    """
    Calcola la forza esponenziale applicata all'oscillatore in funzione del tempo.
    
    Parametri:
    t : float
        Tempo corrente
    tau : float
        Costante di tempo
    n : int
        Esponente della potenza
    F_0 : float
        Ampiezza della forza esterna
    
    Ritorna:
    F : float
        Valore della forza al tempo t
    """
    return F_0 * (t / tau)**alpha *np.exp(-t / tau)  # Forza decrescente esponenzialmente

def oscillatore_forzato(r, t, funzione_forza, C=0.5, k=3.0, m=0.5, args_forza=None):
    """
    Risolve l'equazione differenziale dell'oscillatore armonico forzato:
    m * d^2r/dt^2 + C * dr/dt + m * omega_0^2 * r = F * cos(omega * t)
    
    Parametri:
    r : array_like
        Condizioni iniziali [r(0), dr/dt(0)]
    t : array_like
        Vettore dei tempi in cui calcolare la soluzione
    C : float
        Coefficiente di smorzamento
    omega_0 : float
        Frequenza naturale dell'oscillatore
    F : float
        Ampiezza della forza esterna
    m : float
        Massa dell'oscillatore
    
    Ritorna:
    r_t : array_like
        Soluzione dell'oscillatore forzato nei tempi specificati
    """
    if args_forza is None:
        args_forza = {}

    gamma = C / (2 * m)
    omega_0 = np.sqrt(k / m)
    F_t = funzione_forza(t, **args_forza)

    dxdt = r[1] # Velocità iniziale
    dydt = - 2 * gamma * r[1] - omega_0**2 * r[0] + F_t / m

    return (dxdt, dydt)

def parse_args():
    parser = argparse.ArgumentParser(description="Simulazione oscillatore armonico forzato")
    parser.add_argument("-f", "--forza", type=str, choices=["seno", "somma_seni", "coseno", "somma_coseni", "impulso", "gradino", "costante", "esponenziale"], default="seno", help="Tipo di forza esterna applicata")
    parser.add_argument("-F0", type=float, default=2.0, help="Ampiezza della forza")
    parser.add_argument("-F01", type=float, default=2.0, help="Ampiezza della forza per il primo termine della somma di seni o coseni")
    parser.add_argument("-F02", type=float, default=1.0, help="Ampiezza della forza per il secondo termine della somma di seni o coseni")
    parser.add_argument("-w", "--omega", type=float, default=2.0, help="Pulsazione della forzante")
    parser.add_argument("-C", type=float, default=0.5, help="Coefficiente di smorzamento")
    parser.add_argument("-k", type=float, default=3.0, help="Costante elastica")
    parser.add_argument("-m", type=float, default=0.5, help="Massa dell'oscillatore")
    parser.add_argument("-a", "--a", type=int, default=1, help="Fattore di moltiplicazione per la frequenza del primo termine della somma di seni o coseni")
    parser.add_argument("-b", "--b", type=int, default=2, help="Fattore di moltiplicazione per la frequenza del secondo termine della somma di seni o coseni")
    parser.add_argument("-t1", "--t1", type=float, default=2.0, help="Tempo di inizio del gradino")
    parser.add_argument("-t2", "--t2", type=float, default=8.0, help="Tempo di fine del gradino")
    parser.add_argument("-t0", "--t0", type=float, default=5.0, help="Tempo in cui l'impulso è centrato")
    parser.add_argument("-alpha", type=float, default=2.0, help="Esponente per la forza esponenziale")
    parser.add_argument("-tau", type=float, default=1.0, help="Costante di tempo per la forza esponenziale")
    parser.add_argument("-t", "--tempo", type=float, default=50.0, help="Tempo totale della simulazione")
    parser.add_argument("-num", "--num_punti", type=int, default=1000000, help="Numero di punti temporali per la simulazione")
    return parser.parse_args()

# Tempi
if __name__ == "__main__":
    args = parse_args()

    # Dizionario per mappare le opzioni di forza alle funzioni corrispondenti
    forza = {
        "seno": (seno, r'$F(t) = F_0 \sin(\omega t)$', {"omega_f": args.omega, "F_0": args.F0}),  
        "somma_seni": (somma_seni, r'$F(t) = F_{01}  \sin(a \omega t) + F_{02} \sin(b \omega t)$', {"omega_f": args.omega, "F_01": args.F01, "F_02": args.F02, "a": 1, "b": 2}),
        "coseno": (coseno, r'$F(t) = F_0 \cos(\omega t)$', {"omega_f": args.omega, "F_0": args.F0}),
        "somma_coseni": (somma_coseni, r'$F(t) = F_{01} \cos(a \omega t) + F_{02} \cos(b \omega t)$', {"omega_f": args.omega, "F_01": args.F01, "F_02": args.F02, "a": 1, "b": 2}),
        "impulso": (impulso, r'$F(t) = F_0 \delta(t - t_0)$', {"F_0": args.F0, "t_0": 5.0}),
        "gradino": (gradino, r'$F(t) = F_0 [H(t - t_1) - H(t - t_2)]$', {"F_0": args.F0, "t_1": 2.0, "t_2": 8.0}),
        "costante": (costante, r'$F(t) = F_0$', {"F_0": args.F0}),
        "esponenziale": (esponenziale, r'$F(t) = F_0 \left(\frac{t}{\tau}\right)^{\alpha} e^{-t/\tau}$', {"F_0": args.F0, "tau": args.tau, "alpha": args.alpha})
    }

    # Seleziona la funzione di forza in base all'argomento passato
    if args.forza in forza:
        funzione_forza, label_forza, args_forza = forza[args.forza]
    else:
        raise ValueError("Tipo di forza non supportato")

    tempi = np.linspace(0, args.tempo, args.num_punti)  # Vettore dei tempi da 0 a 50 secondi

    vel_inizale = 0.0 # Velocità iniziale
    pos_iniziale = 0.0 # Posizione iniziale

    soluzione_y = integrate.odeint(oscillatore_forzato, [pos_iniziale, vel_inizale], tempi, args=(funzione_forza, args.C, args.k, args.m, args_forza))

    # Grafico della soluzione dell'oscillatore forzato
    plt.figure(figsize=(14, 7))
    plt.plot(tempi, funzione_forza(tempi, **args_forza), label=f'Forza esterna {label_forza}', color='orange', linestyle='--')
    plt.plot(tempi, soluzione_y[:, 0], label='Posizione $y(t)$', color='blue')
    plt.plot(tempi, soluzione_y[:, 1], label='Velocità $v(t)$', color='green')

    # Formattazione del grafico
    plt.title('Oscillatore armonico forzato')
    plt.xlabel('Tempo $t$ [s]')
    plt.ylabel('Posizione $y(t)$, Velocità $v(t)$ e Forza $F(t)$')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.show()