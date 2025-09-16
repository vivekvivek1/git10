d = {'a': 100, 'b': 200, 'c': 300}
max_key = max(d, key=d.get)
min_key = min(d, key=d.get)
length = len(d)
all_true = all(d.values())
any_true = any(d.values())
type_of_d = type(d)
