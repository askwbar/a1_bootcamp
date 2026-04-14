def read_data(path):
    with open(path,'r') as f:
        data = f.read().strip()
    return data