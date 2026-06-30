deci = float(input("Enter a decimal : "))
whole = int(deci)
binary = ""
while whole > 0 : 
    binary = str(whole % 2) + binary
    whole = whole // 2
frac = deci - int(deci)
bin_frac = ""
while frac > 0 : 
    frac = frac * 2
    bin_frac = bin_frac + str(int(frac))
    frac = frac - int(frac)
print(f" The binary number is : {binary}.{bin_frac}")