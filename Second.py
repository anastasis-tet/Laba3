class Counter:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Counter(self.value + other.value)


counter1 = Counter(5)
counter2 = Counter(15)
counter3 = counter1 + counter2  
print(counter3.value)