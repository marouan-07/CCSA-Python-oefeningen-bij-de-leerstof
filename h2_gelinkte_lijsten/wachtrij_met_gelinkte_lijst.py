class QueueList:

    class Knoop:

        def __init__(self,data=None,volgende=None) -> None:
            self.data = data
            self.volgende = volgende


    def __init__(self) -> None:
        self.kop = None
        self.staart = None

    def is_empty(self):
        return self.kop is None

    def enqueue(self,data):
        nieuwe_knop = self.Knoop(data)

        if self.is_empty():
            self.kop = nieuwe_knop
        else:
            self.staart.volgende = nieuwe_knop

        self.staart = nieuwe_knop

    def front(self):
        return self.kop.data

    def dequeue(self):
        verwijder_element = self.kop.data
        self.kop = self.kop.volgende

        if self.kop is None:
            self.staart = None

        return verwijder_element
    
    def invert(self):
        vorige = None
        huidige = self.kop
        self.staart = self.kop

        while huidige is not None:
            volgende = huidige.volgende
            huidige.volgende = vorige
            vorige = huidige
            huidige = volgende

        self.kop = vorige

# Testen
q = QueueList()
print(q.is_empty())  # moet True geven

q.enqueue("One")
q.enqueue("Two")
print(q.front())     # moet One geven

q.invert()
print(q.front())     # moet Two geven

print(q.dequeue())   # moet Two geven
print(q.dequeue())   # moet One geven
print(q.is_empty())  # moet True geven