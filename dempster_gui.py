from itertools import chain, combinations, product

def powerset(s):
    s = list(s)
    return [frozenset(x) for x in chain.from_iterable(combinations(s, r) for r in range(len(s)+1))]

def normalize_mass(m):
    return sum(m.values())

def bel(m, A):
    A = frozenset(A)
    return sum(m[B] for B in m if B.issubset(A))

def pl(m, A):
    A = frozenset(A)
    return sum(m[B] for B in m if B & A)

def interval(m, A):
    return bel(m, A), pl(m, A)

def complete_mass(Omega, m):
    return 1 - sum(m.get(A,0) for A in powerset(Omega) if A != frozenset(Omega))

def combine_dempster(m1, m2):
    m12 = {}
    K = 0
    for A, B in product(m1, m2):
        I = A & B
        if len(I) == 0:
            K += m1[A]*m2[B]
        else:
            m12[I] = m12.get(I,0) + m1[A]*m2[B]
    for C in m12:
        m12[C] = m12[C]/(1-K)
    return m12, K

def input_mass(Omega, source_name):
    m = {}
    print(f"\n--- Entrer les masses pour {source_name} ---")
    for subset in powerset(Omega):
        if len(subset) == 0:
            continue
        s = ",".join(subset)
        val = input(f"m({s}) = ")
        if val.strip() == "":
            continue
        m[frozenset(subset)] = float(val)
    if frozenset(Omega) not in m:
        m[frozenset(Omega)] = complete_mass(Omega, m)
    return m

# --- Programme principal ---
Omega = set(input("Entrez les éléments de Ω séparés par des virgules: ").split(","))
m1 = input_mass(Omega, "source 1")
m2 = input_mass(Omega, "source 2")
A = set(input("\nEntrez l'ensemble A pour calculer Bel/Pl: ").split(","))

print("\n=== Normalisation ===")
print("Somme m1 =", normalize_mass(m1))
print("Somme m2 =", normalize_mass(m2))

print("\n=== Bel, Pl, Interval ===")
print("Bel(A) =", bel(m1, A))
print("Pl(A) =", pl(m1, A))
print("Interval =", interval(m1, A))

print("\n=== Combinaison de Dempster ===")
m12, K = combine_dempster(m1, m2)
print("K =", K)
print("m12 =", m12)
print("Somme fusion =", sum(m12.values()))