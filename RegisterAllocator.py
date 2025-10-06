"""
RegisterAllocator
"""
from typing import Dict, Optional


class RegisterAllocator:
    def __init__(self) -> None:
        self.registers: Dict[str, Optional[str]] = {"R1": None, "R2": None, "R3": None}
        self.memory: Dict[str, str] = {}
        self._spill_counter: int = 0
        self._reg_order = ["R1", "R2", "R3"]

    def get_register(self, variable: str) -> str:
        for r, v in self.registers.items():
            if v == variable:
                return r

        for r, v in self.registers.items():
            if v is None:
                self.registers[r] = variable
                return r
        return self.spill_and_assign(variable)

    def spill_and_assign(self, variable: str) -> str:
        reg_to_spill = self._choose_spill_register()
        spilled_var = self.registers[reg_to_spill]
        if spilled_var is not None:
            mem_slot = f"mem{self._spill_counter}"
            self._spill_counter += 1
            self.memory[mem_slot] = spilled_var
        # Reasignar el registro a la nueva variable
        self.registers[reg_to_spill] = variable
        return reg_to_spill

    def _choose_spill_register(self) -> str:
        return self._reg_order[0]

    def __str__(self) -> str:
        return f"Registers: {self.registers}\nMemory: {self.memory}"


if __name__ == "__main__":
    allocator = RegisterAllocator()
    print(allocator.get_register('a'))  # Debería asignar R1
    print(allocator.get_register('b'))  # Debería asignar R2
    print(allocator.get_register('c'))  # Debería asignar R3
    print(allocator.get_register('d'))  # Debería hacer spilling de 'a' y asignar R1
    print(allocator)
