class ShortTermMemory:
    def __init__(self):
        self.buffer = []

    def add(self, data):
        self.buffer.append(data)

    def clear(self):
        self.buffer = []
