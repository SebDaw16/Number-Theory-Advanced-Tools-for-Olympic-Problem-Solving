#NTATOPS English, Inglés, Anglais, Englisch, Engels, bukan/tidak Bahasa Inggris
"""
NTATOPS is an interactive Python program designed to support
students working on number-theory problems, particularly problems
in mathematical olympiads. It provides a collection of 
computational tools for exploring common number-theory operations.
The program is intended to assist calculations and check 
intermediate results; it does not claim to solve every olympiad 
problem automatically.
"""
import math
#Download sympy as pip install sympy
from sympy import gcd, lcm

problems="""
Problem 1: Determine if there exists a positive integer greater
than 1000 such that if you remove its first three digits, you get
a number that is 1/2016 times the original number.
Problem 2: The positive integer n and the prime p satisfy that p 
does not divide (3n)! but does divide (3n + 1)! + (3n + 2)!. Show 
that 3 divides p-1.
Problem 3: Find all the solutions of the following equation, in 
which p, q, and r must be (positive) prime numbers: 2pq=7rq+5q+3p
Problem 4: How many positive integers divide 20! 
(20! = 1 x 2 x 3 x ··· x 19 x 20)?
Problem 5: If a and b are positive integers, prove that 19 divides 
11a + 2b if and only if 19 divides 18a + 5b.
"""

with open("problemsNT.txt","w", encoding="utf-8") as file1:
    file1.write(problems)

definitions="""
Prime Number: A prime number is a natural number greater than 1 
that has exactly two distinct positive divisors: 1 and itself. 
Examples: 2, 3, 5, 7, 11,...
Moduli: In modular arithmetic, two integers are considered 
congruent modulo n if they leave the same remainder when divided 
by n. Example: 16 and 6 are congruent modulo 5.
Chinese Remainder Theorem: The Chinese Remainder Theorem (CRT)
states that if we have a system of congruences with pairwise 
coprime moduli (their greatest common divisor is 1), there exists
a unique solution modulo the product of all the moduli.
Quadratic Reciprocity: It helps determine whether a number has 
a square root modulo a prime without having to test every possible 
value.
"""

with open("definitionsNT.txt","w", encoding="utf-8") as file2:
    file2.write(definitions)

"""
1. Determine whether a number is prime or not. We use the square 
root method to check if a number is prime by finding possible 
divisors while using loops. If the number is divisible by any 
integer from 2 to the square root of the number, it is not prime. 
Otherwise, it is prime.
Test Cases:
Input: 16
Output: Number 16 is not prime
Input: 13
Output: Number 13 is prime
"""
def prime_number_eng(prime1e):
    if prime1e==1:
        print(f"Number {prime1e} is not prime")
        return
    else:
        for i in range(2, int(math.sqrt(prime1e))+1):
            if prime1e%i==0:
                print(f"Number {prime1e} is not prime")
                return
        print(f"Number {prime1e} is prime")
"""
2. Determining the quadratic reciprocals of a number given a 
certain module. We use the modular inverse method to find the 
modular inverse of a number with respect to a given module. 
Then, we find the quadratic reciprocals by checking which 
numbers, when squared and taken modulo the module, yield the 
modular inverse. We use lists to store the quadratic reciprocals
and print them at the end. If there are no quadratic reciprocals,
we print a message indicating that.
Test cases:
Inputs:
5
6
Outputs:
The modular inverse of 5 module 6 is 5.
There are no quadratic reciprocals
Inputs:
2
7
Outputs:
The modular inverse of 2 module 7 is 4
Quadratic reciprocals: [2, 5]
"""
def quadratic_reciprocals_eng(number1e, module1e):
    solutions_eng=[]    
    inverse1e=None
    for x in range(1, module1e):
        if (number1e*x)%module1e==1:
            inverse1e=x
            break
    if inverse1e is None:
        print(f"{number1e} has no modular inverse module {module1e}.")
        return
    print(f"The modular inverse of {number1e} module {module1e} is {inverse1e}.")
    for x in range(module1e):
        if (x*x)%module1e==inverse1e:
            solutions_eng.append(x)
    if solutions_eng:
        print(f"Quadratic reciprocals: {solutions_eng}")
    else:
        print("There are no quadratic reciprocals.")
"""
3. Turning a given number into a selected base. We use the 
division-remainder method to convert a decimal number into a 
different base. We repeatedly divide the number by the base 
and store the remainders. The remainders, when read in reverse
order, give us the representation of the number in the new base.
Inputs:
36
5
Output:
Number 36 in base 5: 121
Inputs:
67
9
Output:
Number 67 in base 9: 74
"""
def number_to_base_eng(number2e, base1e):
    original_e=number2e
    digits_e="0123456789"
    result1e=""
    if number2e==0:
        result1e="0"
    while number2e>0:
        remainder=number2e%base1e
        result1e=digits_e[remainder]+result1e
        number2e=number2e//base1e
    return print(f"Number {original_e} in base {base1e}: {result1e}")
"""
4. Descomposition of large numbers. We use the trial division
method to find the prime factors of a given number. We start
with the smallest prime number (2) and divide the number by it
repeatedly until it is no longer divisible. We then move to 
the next prime number and repeat the process until the number
is reduced to 1. We store the prime factors in a list and 
return them as a string, joined by " * ".
Input:
520610
Output:
520610=2 * 5 * 79 * 659
Input:
2025
Output:
2025=3 * 3 * 3 * 3 * 5 * 5
"""
def descomposition_numbers_eng(number3e):
    factors_e=[]
    divisor_e=2
    while number3e>1:
        if number3e%divisor_e==0:
            factors_e.append(str(divisor_e))
            number3e//=divisor_e   
        else:
            divisor_e=divisor_e+1
    result2e=" * ".join(factors_e )
    return result2e
"""
5. Chinese Remainder Theorem given some modular equations. 
We use the Chinese Remainder Theorem to find a solution to a 
system of modular equations. We calculate the product of all 
moduli and then for each equation, we compute the partial
product. We find the modular inverse of the partial product 
with respect to the modulus of the equation. We then 
accumulate the results and take the final result modulo the 
product of all moduli to get the solution. We use matrices 
to store the equations and perform the calculations.
Inputs:
2
3
3
5
Output:
The solution is: 8
"""
def chinese_theorem_eng(equations_e):
    M_E=1
    for equation in equations_e:
        M_E=M_E*equation[1]
    x=0
    for equation in equations_e:
        a_E=equation[0]
        m_E=equation[1]
        M_k=M_E//m_E
        inverse2e=0
        for i in range(1, m_E):
            if (M_k*i)%m_E==1:
                inverse2e=i
                break
        x=x+a_E*M_k*inverse2e
    return x%M_E
"""
6. Providing the gcd and the lcm of the given numbers. 
We use the built-in functions from the sympy library to 
calculate the greatest common divisor (gcd) and least 
common multiple (lcm) of two numbers. The gcd is the 
largest positive integer that divides both numbers without 
leaving a remainder, while the lcm is the smallest positive 
integer that is divisible by both numbers. We print the 
results in a formatted manner.
Inputs:
6
8
Outputs:
gcd(6, 8)=2
lcm(6, 8)=24
"""
def gcd_and_lcm_eng(number4e, number5e):
    print(f"gcd({number4e}, {number5e})={gcd(number4e, number5e)}")
    print(f"lcm({number4e}, {number5e})={lcm(number4e, number5e)}")

def menu_eng1():
    print("Choose an option: ")
    print("1. Determine whether a number is prime or not.")
    print("2. Determining the quadratic reciprocals of a number given a certain module.")
    print("3. Turning a given number into a selected base.")
    print("4. Descomposition of large numbers.")
    print("5. Chinese Remainder Theorem given some modular equations.")
    print("6. Providing the gcd and the lcm of the given numbers.")

def main_eng1():
    while True:
        menu_eng1()
        opt2e=int(input())
        if opt2e==1:
            prime1e=int(input("Provide a number to calculate whether it is prime or not (between 1 and 10000): "))
            if prime1e<1 or prime1e>10000:
                print("Input a number between 1 and 10000.")
            else:
                prime_number_eng(prime1e)
        elif opt2e==2:
            number1e=int(input("Enter the number: "))
            module1e=int(input("Enter the module: "))
            if number1e<2 or module1e<2:
                print("Input a number greater than 1 for both the number and the module.")
            else:
                quadratic_reciprocals_eng(number1e, module1e)
        elif opt2e==3:
            number2e=int(input("Enter the number: "))
            base1e=int(input("Enter the base (2-10): "))
            if number2e<1 or base1e<2 or base1e>10:
                print("Input a non-negative number and a base between 2 and 10.")
            else:
                number_to_base_eng(number2e, base1e)
        elif opt2e==4:
            number3e=int(input("Enter the number: "))
            if number3e<2:
                print("Input a number greater than 1.")
            else:
                result2e=descomposition_numbers_eng(number3e)
                print(f"{number3e}={result2e}")
        elif opt2e==5:
            n_e=int(input("How many equations? "))
            if n_e<1:
                print("Input a number greater than 0.")
            else:
                equations_e=[]
                for i in range(n_e):
                    print("Equation", i+1)
                    a_e=int(input("Remainder: "))
                    m_e=int(input("Modulo: "))
                    equations_e.append([a_e, m_e])
                result2e=chinese_theorem_eng(equations_e)
                print("The solution is:", result2e)
        elif opt2e==6:
            number4e=int(input("Enter the first number: "))
            number5e=int(input("Enter the second number: "))
            if number4e<2 or number5e<2:
                print("Input a number greater than 1 for both numbers.")
            else:
                gcd_and_lcm_eng(number4e, number5e)
        else:
            print ("Input a valid option from 1 to 6")

def main_eng2(file1):
    print("Interesting Number Theory Olympic Problems")
    with open(file1, "r", encoding="utf-8") as f1e:
        print(f1e.read())

def main_eng3(file2):
    print("Number Theory Definitions")
    with open(file2, "r", encoding="utf-8") as f2e:
        print(f2e.read())

def numero_primo_esp(primo1s):
    if primo1s==1:
        print(f"El número {primo1s} no es primo")
        return
    else:
        for i in range(2, int(math.sqrt(primo1s))+1):
            if primo1s%i==0:
                print(f"El número {primo1s} no es primo")
                return
        print(f"El número {primo1s} es primo")

def reciprocos_cuadraticos_esp(numero1s, modulo1s):
    soluciones_s=[]    
    inverso1s=None
    for x in range(1, modulo1s):
        if (numero1s*x)%modulo1s==1:
            inverso1s=x
            break
    if inverso1s is None:
        print(f"{numero1s} no tiene inverso modular en {modulo1s}.")
        return
    print(f"El inverso modular de {numero1s} módulo {modulo1s} es {inverso1s}.")
    for x in range(modulo1s):
        if (x*x)%modulo1s==inverso1s:
            soluciones_s.append(x)
    if soluciones_s:
        print(f"Recíprocos cuadráticos: {soluciones_s}")
    else:
        print("No hay recíprocos cuadráticos.")

def numero_a_base_esp(numero2s, base1s):
    original_s=numero2s
    digitos_s="0123456789"
    resultado1s=""
    if numero2s==0:
        resultado1s="0"
    while numero2s>0:
        residuo=numero2s%base1s
        resultado1s=digitos_s[residuo]+resultado1s
        numero2s=numero2s//base1s
    return print(f"El número {original_s} en base {base1s}: {resultado1s}")

def descomposicion_numeros_esp(numero3s):
    factores_s=[]
    divisor_s=2
    while numero3s>1:
        if numero3s%divisor_s==0:
            factores_s.append(str(divisor_s))
            numero3s//=divisor_s   
        else:
            divisor_s=divisor_s+1
    resultado2s=" * ".join(factores_s )
    return resultado2s

def teorema_chino_esp(ecuaciones_s):
    M_S=1
    for equation in ecuaciones_s:
        M_S=M_S*equation[1]
    x=0
    for equation in ecuaciones_s:
        a_s=equation[0]
        m_s=equation[1]
        M_k=M_S//m_s
        inverso2s=0
        for i in range(1, m_s):
            if (M_k*i)%m_s==1:
                inverso2s=i
                break
        x=x+a_s*M_k*inverso2s
    return x%M_S

def mcd_y_mcm_esp(numero4s, numero5s):
    print(f"mcd({numero4s}, {numero5s})={gcd(numero4s, numero5s)}")
    print(f"mcm({numero4s}, {numero5s})={lcm(numero4s, numero5s)}")

def menu_esp1():
    print("Escoge una opción: ")
    print("1. Determinar si un número es primo.")
    print("2. Determinando los recíprocos cuadráticos de un número dado un módulo determinado.")
    print("3. Convertir un número dado a una base seleccionada.")
    print("4. Descomposición de números grandes.")
    print("5. Teorema del Resto Chino dado algunos sistemas de ecuaciones modulares.")
    print("6. Proporcionar el mcd y el mcm de los números dados.")

def main_esp1():
    while True:
        menu_esp1()
        opt2s=int(input())
        if opt2s==1:
            primo1s=int(input("Proporciona un número para calcular si es primo o no (entre 1 y 10000): "))
            if primo1s<1 or primo1s>10000:
                print("Introduce un número entre 1 y 10000.")
            else:
                numero_primo_esp(primo1s)
        elif opt2s==2:
            numero1s=int(input("Proporciona el número: "))
            modulo1s=int(input("Proporciona el módulo: "))
            if numero1s<2 or modulo1s<2:
                print("Introduce un número mayor que 1 para ambos, el número y el módulo.")
            else:
                reciprocos_cuadraticos_esp(numero1s, modulo1s)
        elif opt2s==3:
            numero2s=int(input("Proporciona el número: "))
            base1s=int(input("Proporciona la base (2-10): "))
            if numero2s<1 or base1s<2 or base1s>10:
                print("Introduce un número no negativo y una base entre 2 y 10.")
            else:
                numero_a_base_esp(numero2s, base1s)
        elif opt2s==4:
            numero3s=int(input("Proporciona el número: "))
            if numero3s<2:
                print("Introduce un número mayor que 1.")
            else:
                resultado2s=descomposicion_numeros_esp(numero3s)
                print(f"{numero3s}={resultado2s}")
        elif opt2s==5:
            n_s=int(input("¿Cuántas ecuaciones? "))
            if n_s<1:
                print("Introduce un número mayor que 0.")
            else:
                ecuaciones_s=[]
                for i in range(n_s):
                    print("Ecuación", i+1)
                    a_s=int(input("Residuo: "))
                    m_s=int(input("Módulo: "))
                    ecuaciones_s.append([a_s, m_s])
                resultado2s=teorema_chino_esp(ecuaciones_s)
                print("La solución es:", resultado2s)
        elif opt2s==6:
            numero4s=int(input("Proporciona el primer número: "))
            numero5s=int(input("Proporciona el segundo número: "))
            if numero4s<2 or numero5s<2:
                print("Introduce un número mayor que 1 para ambos números.")
            else:
                mcd_y_mcm_esp(numero4s, numero5s)
        else:
            print ("Introduce una opción válida del 1 al 6")

def main_esp2(file1):
    print("Problemas Interesantes de Teoría de Números para Olimpiadas")
    with open(file1, "r", encoding="utf-8") as f1s:
            print(f1s.read())

def main_esp3(file2):
    print("Definiciones de Teoría de Números")
    with open(file2, "r", encoding="utf-8") as f2s:
            print(f2s.read())

def primzahl_deu(primzahl1d):
    if primzahl1d==1:
        print(f"Zahl {primzahl1d} ist keine Primzahl")
        return
    else:
        for i in range(2, int(math.sqrt(primzahl1d))+1):
            if primzahl1d%i==0:
                print(f"Zahl {primzahl1d} ist keine Primzahl")
                return
        print(f"Zahl {primzahl1d} ist eine Primzahl")

def quadratische_gegenseitigkeiten_deu(zahl1d, modul1d):
    losungen_deu=[]    
    gegenkeit1d=None
    for x in range(1, modul1d):
        if (zahl1d*x)%modul1d==1:
            gegenkeit1d=x
            break
    if gegenkeit1d is None:
        print(f"{zahl1d} hat keine quadratische Gegenseitigkeiten modul {modul1d}.")
        return
    print(f"Die quadratische Gegenseitigkeit von {zahl1d} modul {modul1d} ist {gegenkeit1d}.")
    for x in range(modul1d):
        if (x*x)%modul1d==gegenkeit1d:
            losungen_deu.append(x)
    if losungen_deu:
        print(f"Quadratische Gegenseitigkeiten: {losungen_deu}")
    else:
        print("Es gibt keine quadratische Gegenseitigkeiten.")

def zahl_zu_basis_deu(zahl2d, basis1d):
    original_d=zahl2d
    nummer_d="0123456789"
    losung1d=""
    if zahl2d==0:
        losung1d="0"
    while zahl2d>0:
        rest=zahl2d%basis1d
        losung1d=nummer_d[rest]+losung1d
        zahl2d=zahl2d//basis1d
    return print(f"Zahl {original_d} zu Basis {basis1d}: {losung1d}")

def zersetzung_zahlen_deu(zahl3d):
    faktoren_d=[]
    teiler_d=2
    while zahl3d>1:
        if zahl3d%teiler_d==0:
            faktoren_d.append(str(teiler_d))
            zahl3d//=teiler_d   
        else:
            teiler_d=teiler_d+1
    losung2d=" * ".join(faktoren_d )
    return losung2d

def chinesische_theorema_deu(gleichungen_d):
    M_D=1
    for gleichung in gleichungen_d:
        M_D=M_D*gleichung[1]
    x=0
    for gleichung in gleichungen_d:
        a_d=gleichung[0]
        m_d=gleichung[1]
        M_k=M_D//m_d
        gegenkeit2d=0
        for i in range(1, m_d):
            if (M_k*i)%m_d==1:
                gegenkeit2d=i
                break
        x=x+a_d*M_k*gegenkeit2d
    return x%M_D

def ggt_und_kgv_deu(zahl4d, zahl5d):
    print(f"gcd({zahl4d}, {zahl5d})={gcd(zahl4d, zahl5d)}")
    print(f"lcm({zahl4d}, {zahl5d})={lcm(zahl4d, zahl5d)}")

def menu_deu1():
    print("Wählen Sie eine Option: ")
    print("1. Bestimmen, ob eine Zahl prim ist oder nicht.")
    print("2. Bestimmen der quadratischen Gegenseitigkeiten einer Zahl gegeben ein bestimmtes Modul.")
    print("3. Umwandlung einer gegebenen Zahl in eine ausgewählte Basis.")
    print("4. Zerlegung großer Zahlen.")
    print("5. Chinesisches Restklassentheorem gegeben einige modulare Gleichungen.")
    print("6. Bestimmen des ggt und des kgv der gegebenen Zahlen.")

def main_deu1():
    while True:
        menu_deu1()
        opt2d=int(input())
        if opt2d==1:
            primzahl1d=int(input("Geben Sie eine Zahl ein, um zu berechnen, ob sie prim ist oder nicht (zwischen 1 und 10000): "))
            if primzahl1d<1 or primzahl1d>10000:
                print("Geben Sie eine Zahl zwischen 1 und 10000 ein.")
            else:
                primzahl_deu(primzahl1d)
        elif opt2d==2:
            zahl1d=int(input("Geben Sie die Zahl ein: "))
            modul1d=int(input("Geben Sie das Modul ein: "))
            if zahl1d<2 or modul1d<2:
                print("Geben Sie eine Zahl größer als 1 für beide, die Zahl und das Modul.")
            else:
                quadratische_gegenseitigkeiten_deu(zahl1d, modul1d)
        elif opt2d==3:
            zahl2d=int(input("Geben Sie die Zahl ein: "))
            basis1d=int(input("Geben Sie die Basis ein (2-10): "))
            if zahl2d<1 or basis1d<2 or basis1d>10:
                print("Geben Sie eine nicht-negative Zahl und eine Basis zwischen 2 und 10 ein.")
            else:
                zahl_zu_basis_deu(zahl2d, basis1d)
        elif opt2d==4:
            zahl3d=int(input("Geben Sie die Zahl ein: "))
            if zahl3d<2:
                print("Geben Sie eine Zahl größer als 1 ein.")
            else:
                losung2d=zersetzung_zahlen_deu(zahl3d)
                print(f"{zahl3d}={losung2d}")
        elif opt2d==5:
            n_d=int(input("Wie viele Gleichungen? "))
            if n_d<1:
                print("Geben Sie eine Zahl größer als 0 ein.")
            else:
                gleichungen_d=[]
                for i in range(n_d):
                    print("Gleichung", i+1)
                    a_d=int(input("Restklass: "))
                    m_d=int(input("Modul: "))
                    gleichungen_d.append([a_d, m_d])
                losung2d=chinesische_theorema_deu(gleichungen_d)
                print("Die Lösung ist:", losung2d)
        elif opt2d==6:
            zahl4d=int(input("Geben Sie die erste Zahl ein: "))
            zahl5d=int(input("Geben Sie die zweite Zahl ein: "))
            if zahl4d<2 or zahl5d<2:
                print("Geben Sie eine Zahl größer als 1 für beide Zahlen ein.")
            else:
                ggt_und_kgv_deu(zahl4d, zahl5d)
        else:
            print ("Geben Sie eine gültige Option von 1 bis 6 ein")

def main_deu2(file1):
    print("Interessante Zahlentheorie Olympische Probleme")
    with open(file1, "r", encoding="utf-8") as f1d:
            print(f1d.read())

def main_deu3(file2):
    print("Zahlentheorie Definitionen")
    with open(file2, "r", encoding="utf-8") as f2d:
            print(f2d.read())

def nombre_premier_fra(premier1f):
    if premier1f==1:
        print(f"Le nombre {premier1f} n'est pas un nombre premier")
        return
    else:
        for i in range(2, int(math.sqrt(premier1f))+1):
            if premier1f%i==0:
                print(f"Le nombre {premier1f} n'est pas un nombre premier")
                return
        print(f"Le nombre {premier1f} est un nombre premier")

def reciproques_quadratiques_fra(nombre1f, modulo1f):
    solutions_f=[]    
    inverse1f=None
    for x in range(1, modulo1f):
        if (nombre1f*x)%modulo1f==1:
            inverse1f=x
            break
    if inverse1f is None:
        print(f"{nombre1f} n'a pas d'inverse modular dans {modulo1f}.")
        return
    print(f"L'inverse modular de {nombre1f} modulo {modulo1f} est {inverse1f}.")
    for x in range(modulo1f):
        if (x*x)%modulo1f==inverse1f:
            solutions_f.append(x)
    if solutions_f:
        print(f"Réciproques quadratiques: {solutions_f}")
    else:
        print("Il n'y a pas de réciproques quadratiques.")

def nombre_a_base_fra(nombre2f, base1f):
    original_f=nombre2f
    chiffres_f="0123456789"
    resultat1f=""
    if nombre2f==0:
        resultat1f="0"
    while nombre2f>0:
        reste=nombre2f%base1f
        resultat1f=chiffres_f[reste]+resultat1f
        nombre2f=nombre2f//base1f
    return print(f"Le nombre {original_f} en base {base1f}: {resultat1f}")

def decomposition_nombres_fra(nombre3f):
    facteurs_f=[]
    diviseur_f=2
    while nombre3f>1:
        if nombre3f%diviseur_f==0:
            facteurs_f.append(str(diviseur_f))
            nombre3f//=diviseur_f   
        else:
            diviseur_f=diviseur_f+1
    resultat2f=" * ".join(facteurs_f )
    return resultat2f

def theoreme_chinois_fra(equations_f):
    M_F=1
    for equation in equations_f:
        M_F=M_F*equation[1]
    x=0
    for equation in equations_f:
        a_f=equation[0]
        m_f=equation[1]
        M_k=M_F//m_f
        inverse2f=0
        for i in range(1, m_f):
            if (M_k*i)%m_f==1:
                inverse2f=i
                break
        x=x+a_f*M_k*inverse2f
    return x%M_F

def dcm_et_mcm_fra(nombre4f, nombre5f):
    print(f"mcd({nombre4f}, {nombre5f})={gcd(nombre4f, nombre5f)}")
    print(f"mcm({nombre4f}, {nombre5f})={lcm(nombre4f, nombre5f)}")

def menu_fra1():
    print("Choisissez une option: ")
    print("1. Déterminer si un nombre est premier.")
    print("2. Déterminer les réciproques quadratiques d'un nombre donné un module donné.")
    print("3. Convertir un nombre donné à une base sélectionnée.")
    print("4. Décomposition de nombres grands.")
    print("5. Théorème du reste chinois donné certains systèmes d'équations modulaires.")
    print("6. Donner le mcd et le mcm des nombres donnés.")

def main_fra1():
    while True:
        menu_fra1()
        opt2f=int(input())
        if opt2f==1:
            premier1f=int(input("Donnez un nombre entre 1 et 10000 pour voir si est premier: "))
            if premier1f<1 or premier1f>10000:
                print("Donnez un nombre entre 1 et 10000.")
            else:
                nombre_premier_fra(premier1f)
        elif opt2f==2:
            nombre1f=int(input("Donnez le nombre: "))
            module1f=int(input("Donnez le module: "))
            if nombre1f<2 or module1f<2:
                print("Donnez un nombre supérieur à 1 pour les deux, le nombre et le module.")
            else:
                reciproques_quadratiques_fra(nombre1f, module1f)
        elif opt2f==3:
            nombre2f=int(input("Donnez le nombre: "))
            base1f=int(input("Donnez la base (2-10): "))
            if nombre2f<1 or base1f<2 or base1f>10:
                print("Donnez un nombre non négatif et une base entre 2 et 10.")
            else:
                nombre_a_base_fra(nombre2f, base1f)
        elif opt2f==4:
            nombre3f=int(input("Donnez le nombre: "))
            if nombre3f<2:
                print("Donnez un nombre supérieur à 1.")
            else:
                resultat2f=decomposition_nombres_fra(nombre3f)
                print(f"{nombre3f}={resultat2f}")
        elif opt2f==5:
            n_f=int(input("Combien d'équations? "))
            if n_f<1:
                print("Donnez un nombre supérieur à 0.")
            else:
                equations_f=[]
                for i in range(n_f):
                    print("Équation", i+1)
                    a_f=int(input("Residuo: "))
                    m_f=int(input("Módulo: "))
                    equations_f.append([a_f, m_f])
                resultat2f=theoreme_chinois_fra(equations_f)
                print("La solution est:", resultat2f)
        elif opt2f==6:
            nombre4f=int(input("Donnez le premier nombre: "))
            nombre5f=int(input("Donnez le deuxième nombre: "))
            if nombre4f<2 or nombre5f<2:
                print("Donnez un nombre supérieur à 1 pour les deux nombres.")
            else:
                dcm_et_mcm_fra(nombre4f, nombre5f)
        else:
            return print ("Donnez une option valide de 1 à 6")

def main_fra2(file1):
    print("Problemes Intéressants de Théorie des Nombres pour les Olympiades")
    with open(file1, "r", encoding="utf-8") as f1f:
            print(f1f.read())

def main_fra3(file2):
    print("Définitions de Théorie des Nombres")
    with open(file2, "r", encoding="utf-8") as f2f:
            print(f2f.read())

def priemgetal_ned(priem1n):
    if priem1n==1:
        print(f"De nummer {priem1n} is geen priemgetal")
        return
    else:
        for i in range(2, int(math.sqrt(priem1n))+1):
            if priem1n%i==0:
                print(f"De nummer {priem1n} is geen priemgetal")
                return
        print(f"De nummer {priem1n} is een priemgetal")

def kwadratische_wederkers_ned(nummer1n, module1n):
    oplossingen_n=[]    
    omgekeerd1n=None
    for x in range(1, module1n):
        if (nummer1n*x)%module1n==1:
            omgekeerd1n=x
            break
    if omgekeerd1n is None:
        print(f"{nummer1n} heeft geen inverse modulo {module1n}.")
        return
    print(f"De inverse modular van {nummer1n} modulo {module1n} is {omgekeerd1n}.")
    for x in range(module1n):
        if (x*x)%module1n==omgekeerd1n:
            oplossingen_n.append(x)
    if oplossingen_n:
        print(f"Kwadratische wederkeren: {oplossingen_n}")
    else:
        print("Geen kwadratische wederkeren.")

def nummer_naar_basis_ned(nummer2n, basis1n):
    original_n=nummer2n
    cijfers_n="0123456789"
    resultaat1n=""
    if nummer2n==0:
        resultaat1n="0"
    while nummer2n>0:
        residu=nummer2n%basis1n
        resultaat1n=cijfers_n[residu]+resultaat1n
        nummer2n=nummer2n//basis1n
    return print(f"Het getal {original_n} in basis {basis1n}: {resultaat1n}")

def afbroking_nummeren_ned(nummer3n):
    factoren_n=[]
    deler_n=2
    while nummer3n>1:
        if nummer3n%deler_n==0:
            factoren_n.append(str(deler_n))
            nummer3n//=deler_n   
        else:
            deler_n=deler_n+1
    resultaat2n=" * ".join(factoren_n )
    return resultaat2n

def chinese_stelling_ned(vergelijkingen_n):
    M_N=1
    for vergelijking in vergelijkingen_n:
        M_N=M_N*vergelijking[1]
    x=0
    for vergelijking in vergelijkingen_n:
        a_n=vergelijking[0]
        m_n=vergelijking[1]
        M_k=M_N//m_n
        omgekeerd2n=0
        for i in range(1, m_n):
            if (M_k*i)%m_n==1:
                omgekeerd2n=i
                break
        x=x+a_n*M_k*omgekeerd2n
    return x%M_N

def mgd_en_mv_ned(nummer4n, nummer5n):
    print(f"mgd({nummer4n}, {nummer5n})={gcd(nummer4n, nummer5n)}")
    print(f"mv({nummer4n}, {nummer5n})={lcm(nummer4n, nummer5n)}")

def menu_ned1():
    print("Kies een optie: ")
    print("1. Bepalen of een getal een priemgetal is.")
    print("2. Bepalen van de kwadratische reciproque van een getal met een bepaalde module.")
    print("3. Een getal converteren naar een geselecteerde basis.")
    print("4. Ontbinding van grote getallen.")
    print("5. De Chinese Reststelling gegeven enkele systemen van modulaire vergelijkingen.")
    print("6. Bepalen van de grootste gemene deler en het kleinste gemene veelvoud van twee getallen.")

def main_ned1():
    while True:
        menu_ned1()
        opt2n=int(input())
        if opt2n==1:
            priem1n=int(input("Geef een getal op om te controleren of het een priemgetal is (tussen 1 en 10000): "))
            if priem1n<1 or priem1n>10000:
                print("Voer een getal in tussen 1 en 10000.")
            else:
                priemgetal_ned(priem1n)
        elif opt2n==2:
            nummer1n=int(input("Geef een getal: "))
            module1n=int(input("Geef de module: "))
            if nummer1n<2 or module1n<2:
                print("Geef een getal groter dan 2 voor het getal en de module.")
            else:
                kwadratische_wederkers_ned(nummer1n, module1n)
        elif opt2n==3:
            nummer2n=int(input("Geef het getal: "))
            basis1n=int(input("Geef de basis (2-10): "))
            if nummer2n<1 or basis1n<2 or basis1n>10:
                print("Geef een niet negatief getal en een grondtal tussen 2 en 10.")
            else:
                nummer_naar_basis_ned(nummer2n, basis1n)
        elif opt2n==4:
            nummer3n=int(input("Geef het getal: "))
            if nummer3n<2:
                print("Geef een getal dat groter is dan 1.")
            else:
                resultaat2n=afbroking_nummeren_ned(nummer3n)
                print(f"{nummer3n}={resultaat2n}")
        elif opt2n==5:
            n_n=int(input("Hoeveel vergelijkingen? "))
            if n_n<1:
                print("Geef een getal dat groter is dan 0.")
            else:
                vergelijkingen_n=[]
                for i in range(n_n):
                    print("Vergelijking", i+1)
                    a_n=int(input("Residu: "))
                    m_n=int(input("Módulo: "))
                    vergelijkingen_n.append([a_n, m_n])
                resultaat2n=chinese_stelling_ned(vergelijkingen_n)
                print("De oplossing is", resultaat2n)
        elif opt2n==6:
            nummer4n=int(input("Geef het eerste getal: "))
            nummer5n=int(input("Geef het tweede getal: "))
            if nummer4n<2 or nummer5n<2:
                print("Geef een getal dat groter is dan 1 voor beide getalen.")
            else:
                mgd_en_mv_ned(nummer4n, nummer5n)
        else:
            print ("Geef een optie geldig van 1 naar 6")

def main_ned2(file1):
    print("Interessante Probleme")
    with open(file1, "r", encoding="utf-8") as f1n:
            print(f1n.read())

def main_ned3(file2):
    print("Getaltheorie Definitionen")
    with open(file2, "r", encoding="utf-8") as f2n:
            print(f2n.read())

def menu_english():
    print("Choose an option: ")
    print("1. Number Theory Advanced Tools for Olympic Problem Solving")
    print("2. Interesting Number Theory Olympic Problems")
    print("3. Number Theory Definitions")

def menu_espanol():
    print("Escoge una opción")
    print("1. Herrmaientas Avanzadas de Teoría de Números para Resolución de Problemas Olímpicos")
    print("2. Problemas Olímpicos Interesantes de Teoría de Números")
    print("3. Definiciones de Teoría de Números")    

def menu_deutsch():
    print("Wählen Sie eine Option: ")
    print("1. Fortgeschrittene Werkzeuge der Zahlentheorie für die Lösung von Olympischen Problemen")
    print("2. Interessante Zahlentheorie Olympische Probleme")
    print("3. Zahlentheorie Definitionen")

def menu_francais():
    print("Choisissez une option: ")
    print("1. Outils Avancés de Théorie des Nombres pour la Résolution de Problèmes Olympiques")
    print("2. Problemes Intéressants de Théorie des Nombres pour les Olympiades")
    print("3. Définitions de Théorie des Nombres")

def menu_nederlands():
    print("Kies een optie: ")
    print("1. Geavanceerde Tools voor het Oplossen van Olympische Problemen")
    print("2. Interessante Olympische Problemen met Getaltheorie")
    print("3. Definities van Getaltheorie")

def main_eng():
    while True:
        menu_english()
        opt1e=int(input())
        if opt1e==1:
            main_eng1()
        elif opt1e==2:
            main_eng2("problemsNT.txt")
        elif opt1e==3:
            main_eng3("definitionsNT.txt")
        else:
            return print ("Input a valid option from 1 to 3")

def main_esp():
    while True:
        menu_espanol()
        opt1s=int(input())
        if opt1s==1:
            main_esp1()
        elif opt1s==2:
            main_esp2("problemsNT.txt")
        elif opt1s==3:
            main_esp3("definitionsNT.txt")
        else:
            return print ("Escoge una opción válida entre 1 y 3")

def main_deu():
    while True:
        menu_deutsch()
        opt1d=int(input())
        if opt1d==1:
            main_deu1()
        elif opt1d==2:
            main_deu2("problemsNT.txt")
        elif opt1d==3:
            main_deu3("definitionsNT.txt")
        else:
            return print ("Geben Sie eine gültige Option von 1 bis 6 ein")

def main_fra():
    while True:
        menu_francais()
        opt1f=int(input())
        if opt1f==1:
            main_fra1()
        elif opt1f==2:
            main_fra2("problemsNT.txt")
        elif opt1f==3:
            main_fra3("definitionsNT.txt")
        else:
            return print ("Donnez une option valide de 1 à 6")

def main_ned():
    while True:
        menu_nederlands()
        opt1n=int(input())
        if opt1n==1:
            main_ned1()
        elif opt1n==2:
            main_ned2("problemsNT.txt")
        elif opt1n==3:
            main_ned3("definitionsNT.txt")
        else:
            return print ("Geef een optie geldig van 1 naar 6")
        
def menu_language():
    print("Choose a language: ")
    print("1. English")
    print("2. Spanish")
    print("3. German")
    print("4. French")
    print("5. Dutch")
    print("6. Exit")

def main():
    while True:
        menu_language()
        opt=int(input())
        if opt==1:
            main_eng()
        elif opt==2:
            main_esp()
        elif opt==3:
            main_deu()
        elif opt==4:
            main_fra()
        elif opt==5:
            main_ned()
        elif opt==6:
            print("Goodbye")
            break
        else:
            return print("Input a valid option from 1 to 6")
main()
