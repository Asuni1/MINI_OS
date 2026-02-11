# filesystem.py

class FileSystem:
    # We no longer store files here; we use the VFS nodes.
    # We remove the unused 'self.files' seen in the old shell code.
    
    def write_file(self, vfs_instance, file_name, data):
        """Writes content to a file via the VFS node."""
        file_node = vfs_instance.get_file_node(file_name)
        if file_node and not file_node.is_dir:
            file_node.content = data
            print("Written to file.")
        else:
            print(f"Error: File '{file_name}' not found.")

    def read_file(self, vfs_instance, file_name):
        """Reads content from a file via the VFS node."""
        file_node = vfs_instance.get_file_node(file_name)
        if file_node and not file_node.is_dir:
            print(file_node.content)
        else:
            print(f"Error: File '{file_name}' not found.")