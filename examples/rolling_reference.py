def solve(data):
    values, w = data['values'], data['window']
    return [sum(values[i:i+w])/w for i in range(len(values)-w+1)]
