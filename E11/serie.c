// Modulo per le serie (armonica)

double armonica(int n){
    if (n <= 0) return 0.0;
    double somma = 0.0;
    for(int i = 1; i <= n; i++) {
        somma += 1.0 / i;
    }
    return somma;
}