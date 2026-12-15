def limited_hash(left, right, hash_function=hash):
    def limited(obj):
        return left + (hash_function(obj) - left) % (right - left + 1)
    return limited


hash_function = limited_hash(10, 15)

print(hash_function(10))
print(hash_function(11))
print(hash_function(15))
