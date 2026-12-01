dataset = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]


def create_batches(data, batchsize):
    for i in range(0, len(data), batchsize):
        part = data[i : i + batchsize]
        yield part


for batch in create_batches(dataset, 4):
    print(batch)
