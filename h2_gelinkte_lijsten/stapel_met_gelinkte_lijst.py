class StackList:

    class Knoop:
        def __init__(self, data=None, volgende=None):
            self.data = data
            self.volgende = volgende

    def __init__(self):
        self.t = None

    def is_empty(self):
        return self.t is None

    def push(self, data):
        hulp = StackList.Knoop(data, self.t)
        self.t = hulp

    def peek(self):
        return self.t.data

    def pop(self):
        verwijderde_knoop = self.t
        self.t = self.t.volgendewat
        return verwijderde_knoop.data

# TESTEN

s = StackList()
s.push("This")
s.push("Is")
s.push("A Test")
print(s.peek())     # moet A Test geven
print(s.pop())      # moet A Test geven
print(s.pop())      # moet Is geven
print(s.is_empty()) # moet False geven
print(s.pop())      # moet This geven
print(s.is_empty()) # moet True geven
