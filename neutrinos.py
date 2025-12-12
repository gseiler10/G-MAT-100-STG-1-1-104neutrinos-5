#!/usr/bin/env python3
import sys
import math

def calculate_initial_sums(n, a, h, sd):
    if n < 0 or sd < 0 or h <= 0:
        raise ValueError
    
    if n == 0 and (a != 0 or h != 0 or sd != 0):
        raise ValueError

    sum_v = n * a
    
    # 1/H = (1/n) * Sum(1/xi) => Sum(1/xi) = n/H
    sum_i = n / h if n > 0 and h != 0 else 0.0

    # sd^2 = (Sum(xi^2)/n) - a^2 => Sum(xi^2) = n * (sd^2 + a^2)
    sum_s = n * (sd**2 + a**2)

    if sum_s < 0:
        raise ValueError

    return sum_v, sum_i, sum_s

def update_statistics(n, sum_v, sum_i, sum_s, new_value):
    n_new = n + 1
    sum_v_new = sum_v + new_value
    sum_i_new = sum_i + (1.0 / new_value)
    sum_s_new = sum_s + (new_value**2)

    a_new = sum_v_new / n_new
    
    q_new = math.sqrt(sum_s_new / n_new)
    
    h_new = n_new / sum_i_new

    sd_squared = q_new**2 - a_new**2
    
    # Sécurité contre les erreurs d'arrondi
    sd_new = math.sqrt(max(0.0, sd_squared))

    return n_new, a_new, h_new, sd_new, q_new, sum_v_new, sum_i_new, sum_s_new

def print_results(n, a, h, sd, q):
    # Formatage strict à 2 décimales comme dans l'exemple
    print(f"Number of values:\n{n}")
    print(f"Standard deviation:\n{sd:.2f}")
    print(f"Arithmetic mean:\n{a:.2f}")
    print(f"Root mean square:\n{q:.2f}")
    print(f"Harmonic mean:\n{h:.2f}")

def display_help():
    print("USAGE")
    print("    ./104neutrinos n a h sd")
    print("DESCRIPTION")
    print("    n    nombre de valeurs")
    print("    a    moyenne arithmétique")
    print("    h    moyenne harmonique")
    print("    sd   écart-type")
    sys.exit(0)

def main():
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        display_help()
    
    if len(sys.argv) != 5:
        sys.exit(84)

    try:
        n_current = int(sys.argv[1])
        a_current = float(sys.argv[2])
        h_current = float(sys.argv[3])
        sd_current = float(sys.argv[4])
        
        # Initialisation des sommes et vérification de la cohérence des arguments
        sum_v, sum_i, sum_s = calculate_initial_sums(n_current, a_current, h_current, sd_current)
        q_current = math.sqrt(sd_current**2 + a_current**2) if n_current > 0 else 0.0
            
    except (ValueError, ZeroDivisionError):
        # Capture toutes les erreurs de format (non-numérique) ou de cohérence (négatif, h=0)
        sys.exit(84)
        
    
    while True:
        try:
            sys.stdout.write("Enter next value: ")
            sys.stdout.flush() 
            line = sys.stdin.readline().strip()
            
            if not line:
                continue

            if line.upper() == "END":
                sys.exit(0) # Sortie normale (code 0)

            try:
                new_value = float(line)
                # La vitesse doit être positive (n > 0)
                if new_value <= 0: 
                    sys.exit(84)
                    
            except ValueError:
                # Saisie qui n'est ni un nombre ni "END"
                sys.exit(84)

            (n_current, a_current, h_current, sd_current, q_current, 
             sum_v, sum_i, sum_s) = update_statistics(
                 n_current, sum_v, sum_i, sum_s, new_value)
            
            print_results(n_current, a_current, h_current, sd_current, q_current)
            
        except (EOFError, KeyboardInterrupt):
            sys.exit(0) # Sortie propre si Ctrl+D ou Ctrl+C est utilisé
        except Exception:
            sys.exit(84)

if __name__ == "__main__":
    main()