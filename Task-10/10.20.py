d1 = {'a': 10, 'b': 20, 'c': 30}
d2 = {'d': 40, 'e': 50, 'f': 60}
d_empty = dict()
val_a = d1.get('a')
keys = d1.keys()
values = d1.values()
items = d1.items()
length_d1 = len(d1)
d1['d'] = 40
d1.update({'e': 50, 'f': 60})
d1.setdefault('g', 70)
d1['b'] = 100
d1.pop('b')
d1.popitem()
d1.clear()
key_exists = 'key' in d1.keys()
d1.update(d2)
d3 = {**d1, **d2}
d2 = d1.copy()
max_key = max(d1)
min_key = min(d1)
