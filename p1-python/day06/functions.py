def kg_to_mt(kg):
    return kg/1000

print(kg_to_mt(12000))
print(kg_to_mt(10))
print(kg_to_mt(90000))

def calc_yield(input_qty, output_qty):
    return f"{round((output_qty/input_qty) * 100, 2)}%"

print(calc_yield(1023,123))
print(calc_yield(232,4))
print(calc_yield(124,5))

def classify_variance(pct):
    if pct <= -5:
        return "Behind Schedule"
    elif -5 < pct < 5:
        return "On schedule"
    elif pct >= 5:
        return "Ahead of schedule"

print(classify_variance(2))
print(classify_variance(-8))
print(classify_variance(12))

def indian_format(n):
    pair_list = []
    s = str(n)
    if len(s) <= 3:
        return s
    last3 = s[-3:]
    rest = s[:-3]
    while rest:
        pair_list.insert(0, rest[-2:])
        rest = rest[:-2]
    return ",".join(pair_list) + "," + last3

print(indian_format(10000139))
print(indian_format(199992932566))
print(indian_format(138434564569))
