def iter_chunks(iterable, size: int):
    if size <= 0:
        raise ValueError("size must be positive")
    chunk = []
    for item in iterable:
        chunk.append(item)
        if len(chunk) == size:
            yield chunk
            chunk = []
    if chunk:
        yield chunk


for batch in iter_chunks([1, 2, 3, 4, 5], size=2):
    print(batch)  # [1, 2], [3, 4], [5]
