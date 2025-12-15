#!/usr/bin/env python3
import sys
import math

def calculate_initial_sums(n, a, h, sd):
    if n < 0 or sd < 0 or h <= 0:
        raise ValueError
    if n == 0:
        return 0.0, 0.0, 0.0
    sum_v = n * a
    sum_i = n / h
    sum_s = n * (sd**2 + a**2)

    return sum_v, sum_i, sum_s

def update_statistics(n, sum_v, sum_i, sum_s, new_value):
    n_new = n + 1
    sum_v_new = sum_v + new_value
    sum_i_new = sum_i + (1.0 / new_value)
    sum_s_new = sum_s + (new_value**2)
    a_new = sum_v_new / n_new
    q_new = math.sqrt(sum_s_new / n_new)
    h_new = n_new / sum_i_new
    variance = (sum_s_new / n_new) - (a_new**2)
    sd_new = math.sqrt(max(0.0, variance))

    return n_new, a_new, h_new, sd_new, q_new, sum_v_new, sum_i_new, sum_s_new

def print_results(n, a, h, sd, q):
    print(f"\tNumber of values:\n\t{n}")
    print(f"\tStandard deviation:\n\t{sd:.2f}")
    print(f"\tArithmetic mean:\n\t{a:.2f}")
    print(f"\tRoot mean square:\n\t{q:.2f}")
    print(f"\tHarmonic mean:\n\t{h:.2f}")
    print("")

def main():
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        print("USAGE")
        print("\t./104neutrinos n a h sd")
        print("DESCRIPTION")
        print("\tn\tnumber of values")
        print("\ta\tarithmetic mean")
        print("\th\tharmonic mean")
        print("\tsd\tstandard deviation")
        sys.exit(0)
    
    if len(sys.argv) != 5:
        sys.exit(84)

    try:
        n_start = int(sys.argv[1])
        a_start = float(sys.argv[2])
        h_start = float(sys.argv[3])
        sd_start = float(sys.argv[4])
        sum_v, sum_i, sum_s = calculate_initial_sums(n_start, a_start, h_start, sd_start)
        q_start = math.sqrt(sd_start**2 + a_start**2) if n_start > 0 else 0.0
        n, a, h, sd, q = n_start, a_start, h_start, sd_start, q_start

    except (ValueError, ZeroDivisionError, OverflowError):
        sys.exit(84)
    while True:
        try:
            sys.stdout.write("Enter next value: ")
            sys.stdout.flush()

            line = sys.stdin.readline()
            if not line: 
                sys.exit(0)                
            line = line.strip()
            if line.upper() == "END":
                sys.exit(0)
            try:
                new_val = float(line)
                if new_val <= 0:
                    sys.exit(84)
            except ValueError:
                sys.exit(84)
            (n, a, h, sd, q, sum_v, sum_i, sum_s) = update_statistics(n, sum_v, sum_i, sum_s, new_val)
            print_results(n, a, h, sd, q)
        except (KeyboardInterrupt, EOFError):
            sys.exit(0)
        except Exception:
            sys.exit(84)

if __name__ == "__main__":
    main()