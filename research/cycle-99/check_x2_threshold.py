import mpmath as mp

mp.mp.dps = 50

def F1(x):
    return mp.log(1 + 1/x) / mp.log(x)

def F2(y):
    return mp.log(1 + 1/(y*(y + 1))) / mp.log(y)

# Notice: for y = sqrt(2*x), what is F2(y) vs F1(x)?
#   F2(sqrt(2*x)) = log(1 + 1/(2*x + sqrt(2*x))) / (0.5 * log(2*x))
#                 ~ (1 / (2*x)) / (0.5 * log(x)) = 1 / (x * log(x))
# Wait: because log(2*x) = log(x) + log(2) > log(x), to make 0.5 * y^2 * log(y) = x * log(x),
# we actually have y = sqrt(2*x * log(x) / log(2*x)) < sqrt(2*x)!
# Let's check the exact value of x2 / sqrt(2*x1) for x1 in [3e13, 1e20]!

for log10_x1 in [13.477, 15, 17, 19, 20]:
    x1 = mp.mpf(10)**log10_x1
    eps = F1(x1)
    # Solve F2(x2) = eps
    x2 = mp.findroot(lambda y: F2(y) - eps, mp.sqrt(2 * x1))
    ratio = x2 / mp.sqrt(2 * x1)
    # Also check formula sqrt(2*x1 * log(x1) / log(2*x1))
    asymp_x2 = mp.sqrt(2 * x1 * mp.log(x1) / mp.log(2 * x1))
    print(f"x1 = 10^{log10_x1:6.3f}: x2 = {mp.nstr(x2, 12)} | x2/sqrt(2*x1) = {mp.nstr(ratio, 8)} | x2/asymp = {mp.nstr(x2/asymp_x2, 10)}")
