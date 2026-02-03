from memory.short_term import ShortTermMemory
from memory.long_term import LongTermMemory
from agent.memory_manager import MemoryManager

class Agent:
    def __init__(self):
        self.stm = ShortTermMemory()
        self.ltm = LongTermMemory()
        self.memory_manager = MemoryManager(self.ltm)

    def run_task(self, task, low_value=False):
        self.stm.add(task)
        self.memory_manager.add_memory(task, low_value)
        self.memory_manager.retrieve(task)
        self.stm.clear()
