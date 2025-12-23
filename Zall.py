class Zall:
    def __init__(self, Zall_id: int, capacity: int):
        self.Zall_id = Zall_id
        self.capacity = capacity

    def __str__(self):
        return f"{self.Zall_id};{self.capacity}"
