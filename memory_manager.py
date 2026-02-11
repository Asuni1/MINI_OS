# memory_manager.py

class MemoryBlock:
    """Represents a fixed segment of main memory."""
    def __init__(self, size, block_id):
        self.size = size
        self.is_free = True
        self.allocated_to = None
        self.block_id = block_id

class MemoryManager:
    def __init__(self):
        self.memory_blocks = []
        self.block_counter = 0

    def add_memory(self, size):
        """Implements the 'addmemory <size>' command."""
        try:
            size_int = int(size)
        except ValueError:
            print("Error: Invalid size. Must be an integer.")
            return

        self.block_counter += 1
        new_block = MemoryBlock(size_int, self.block_counter)
        self.memory_blocks.append(new_block)
        print(f"Memory block {new_block.block_id} of size {size_int}KB added.")

    def show_memory(self):
        """Implements the 'showmemory' command."""
        if not self.memory_blocks:
            print("No memory blocks defined.")
            return

        print("Memory Blocks Status:")
        for block in self.memory_blocks:
            status = "Free" if block.is_free else f"Allocated to {block.allocated_to}"
            print(f"Block {block.block_id}: {block.size}KB - {status}")

    def allocate_memory(self, process_name, size, strategy):
        """Implements the 'allocatememory <process> <size> <strategy>' command."""
        try:
            size_int = int(size)
        except ValueError:
            print("Error: Invalid size. Must be an integer.")
            return

        strategy_lower = strategy.lower()

        if strategy_lower == "firstfit":
            self._allocate_first_fit(process_name, size_int)
        elif strategy_lower == "bestfit":
            self._allocate_best_fit(process_name, size_int)
        else:
            print(f"Error: Unknown strategy '{strategy}'. Use 'firstfit' or 'bestfit'.")

    def free_memory(self, process_name):
        """Implements the 'freememory <process>' command."""
        freed = False
        for block in self.memory_blocks:
            if not block.is_free and block.allocated_to == process_name:
                block.is_free = True
                block.allocated_to = None
                print(f"Memory freed from {process_name}.")
                freed = True
                break 

        if not freed:
            print(f"Error: Process '{process_name}' not found in allocated memory.")

    def _allocate_first_fit(self, process_name, size):
        """Finds the first free block large enough for the request."""
        for block in self.memory_blocks:
            if block.is_free and block.size >= size:
                block.is_free = False
                block.allocated_to = process_name
                print(f"{process_name} allocated to Block {block.block_id}")
                return

        print(f"Error: Cannot allocate {size}KB to {process_name}. No suitable block found (First Fit).")

    def _allocate_best_fit(self, process_name, size):
        """Finds the smallest free block that is large enough for the request."""
        best_block = None
        best_size_diff = float('inf')

        for block in self.memory_blocks:
            if block.is_free and block.size >= size:
                size_diff = block.size - size
                if size_diff < best_size_diff:
                    best_size_diff = size_diff
                    best_block = block

        if best_block:
            best_block.is_free = False
            best_block.allocated_to = process_name
            print(f"{process_name} allocated to Block {best_block.block_id}")
        else:
            print(f"Error: Cannot allocate {size}KB to {process_name}. No suitable block found (Best Fit).")