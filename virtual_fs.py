# virtual_fs.py

class FileNode:
    """Represents a file or a directory (node) in the VFS."""
    def __init__(self, name, is_dir=False, parent=None):
        self.name = name
        self.is_dir = is_dir
        self.children = {}  # Only for directories
        self.parent = parent
        self.content = ""   # For file nodes

class VirtualFileSystem:
    def __init__(self):
        self.root = FileNode("root", is_dir=True)
        self.current_node = self.root

    def get_current_path(self):
        """Constructs and returns the path string (e.g., /college/sem1/)."""
        node = self.current_node
        path_parts = []
        while node is not self.root:
            path_parts.insert(0, node.name)
            node = node.parent
        # Returns path formatted for the prompt: '/' or '/folder/subfolder/'
        return "/" + "/".join(path_parts) + ("/" if self.current_node is not self.root else "")

    def make_directory(self, folder_name):
        """Implements 'mkdir' and 'mkfolder'."""
        if folder_name in self.current_node.children:
            print(f"Folder '{folder_name}' already created.")
            return

        new_node = FileNode(folder_name, is_dir=True, parent=self.current_node)
        self.current_node.children[folder_name] = new_node
        print(f"Folder '{folder_name}' created.")

    def make_file(self, file_name):
        """Implements 'mkfile' and 'createfile'."""
        if file_name in self.current_node.children:
            print(f"File '{file_name}' already created.")
            return

        new_node = FileNode(file_name, is_dir=False, parent=self.current_node)
        self.current_node.children[file_name] = new_node
        print(f"File '{file_name}' created.")

    def change_directory(self, target_name):
        """Implements 'cd' and 'cdv'."""
        if target_name in self.current_node.children:
            child_node = self.current_node.children[target_name]
            if child_node.is_dir:
                self.current_node = child_node
                print(f"Moved to folder '{target_name}'.")
                return True
            else:
                print(f"Error: '{target_name}' is a file, not a directory.")
                return False
        else:
            print(f"Error: Directory '{target_name}' not found.")
            return False

    def move_back(self):
        """Implements 'back' (equivalent to cd ..)."""
        if self.current_node.parent and self.current_node is not self.root:
            self.current_node = self.current_node.parent
            print("Moved back to parent folder.")
        else:
            print("Already at root.")

    def list_contents(self):
        """Implements 'ls' and 'lsv'."""
        if not self.current_node.is_dir:
            print("Error: Current node is not a directory.")
            return

        print(f"Contents of '{self.current_node.name}':")
        for name, node in sorted(self.current_node.children.items(), key=lambda item: (not item[1].is_dir, item[0])):
            item_type = "[folder]" if node.is_dir else "[file]"
            print(f"{item_type} {name}")
            
    def _print_tree_node(self, node, prefix=""):
        """Recursive utility for treev."""
        children = sorted(node.children.values(), key=lambda n: (not n.is_dir, n.name))
        
        for i, child in enumerate(children):
            item_type = "[folder]" if child.is_dir else "[file]"
            print(f"{prefix}{item_type} {child.name}")

            if child.is_dir:
                # Simple prefix for visual tree matching screenshot style
                next_prefix = prefix + " " 
                self._print_tree_node(child, next_prefix)

    def tree_view(self):
        """Implements 'treev'."""
        print("[folder] root")
        self._print_tree_node(self.root)
        
    def get_file_node(self, file_name):
        """Helper to retrieve a file node for read/write."""
        return self.current_node.children.get(file_name)