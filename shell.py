# shell.py - FINAL CONSOLIDATED CODE FOR MINI OS SHELL

from user import UserManager
from filesystem import FileSystem
from virtual_fs import VirtualFileSystem
from process_manager import ProcessManager
from memory_manager import MemoryManager

# ✅ Create global instances of each manager
user_manager = UserManager()
file_system = FileSystem()
virtual_fs = VirtualFileSystem()
process_manager = ProcessManager()
memory_manager = MemoryManager()

def custom_shell():
    while True:
        # Get the current path from the VFS instance
        try:
            current_vfs_path = virtual_fs.get_current_path()
        except AttributeError:
            current_vfs_path = "" 
        
        # Use the virtual path in the prompt
        prompt = f"MiniOS:{current_vfs_path}> " if current_vfs_path else "MiniOS> "
        command = input(prompt).strip() 

        if command == "exit":
            print("Exiting MiniOS...")
            break

        
        
        elif command.startswith("createuser "):
            try:
                _, username, password = command.split()
                user_manager.create_user(username, password)
            except ValueError:
                print("Usage: createuser <username> <password>")

        elif command.startswith("login "):
            try:
                _, username, password = command.split()
                user_manager.login(username, password)
            except ValueError:
                print("Usage: login <username> <password>")

        elif command == "logout":
            user_manager.logout()
        
        elif command == "whoami":
            user_manager.who_ami()

        
        
        elif command.startswith("mkdir ") or command.startswith("mkfolder "):
            if user_manager.is_authenticated():
                folder = command.split(" ", 1)[1]
                virtual_fs.make_directory(folder)
            else:
                print("Access Denied. Please login.")

        elif command.startswith("mkfile ") or command.startswith("createfile "):
            if user_manager.is_authenticated():
                file_name = command.split(" ", 1)[1]
                virtual_fs.make_file(file_name)
            else:
                print("Access Denied. Please login.")

        elif command.startswith("cd ") or command.startswith("cdv "):
            if user_manager.is_authenticated():
                try:
                    target_folder = command.split(" ", 1)[1]
                    virtual_fs.change_directory(target_folder) 
                except Exception:
                    print("Usage: cd/cdv <folder>")
            else:
                print("Access Denied. Please login.")
                
        elif command == "back":
            if user_manager.is_authenticated():
                virtual_fs.move_back()
            else:
                print("Access Denied. Please login.")

        elif command == "ls" or command == "lsv":
            if user_manager.is_authenticated():
                virtual_fs.list_contents()
            else:
                print("Access Denied. Please login.")
                
        elif command == "treev":
            if user_manager.is_authenticated():
                virtual_fs.tree_view()
            else:
                print("Access Denied. Please login.")

        elif command.startswith("writefile "):
            if user_manager.is_authenticated():
                parts = command.split(" ", 2)
                if len(parts) < 3:
                    print("Usage: writefile <filename> <data>")
                else:
                    file_system.write_file(virtual_fs, parts[1], parts[2]) 
            else:
                print("Access Denied. Please login.")

        elif command.startswith("readfile "):
            if user_manager.is_authenticated():
                file_name = command.split(" ", 1)[1]
                file_system.read_file(virtual_fs, file_name)
            else:
                print("Access Denied. Please login.")

        

        elif command.startswith("addprocess "):
            if user_manager.is_authenticated():
                try:
                    _, pid, bt = command.split()
                    process_manager.add_process(pid, int(bt))
                except ValueError:
                    print("Usage: addprocess <pid> <burst_time>")
            else:
                print("Access Denied. Please login.")

        elif command == "runfcfs":
            process_manager.run_fcfs()
            
        elif command == "listprocesses":
            if user_manager.is_authenticated():
                process_manager.list_processes()
            else:
                print("Access Denied. Please login.")

        elif command == "resetprocesses":
            if user_manager.is_authenticated():
                process_manager.reset_processes()
            else:
                print("Access Denied. Please login.")

        
        
        elif command.startswith("addmemory "):
            if user_manager.is_authenticated():
                try:
                    _, size = command.split()
                    memory_manager.add_memory(size)
                except ValueError:
                    print("Usage: addmemory <size_in_KB>")
            else:
                print("Access Denied. Please login.")
                
        elif command == "showmemory":
            if user_manager.is_authenticated():
                memory_manager.show_memory()
            else:
                print("Access Denied. Please login.")
        
        elif command.startswith("allocatememory "):
            if user_manager.is_authenticated():
                try:
                    
                    _, process, size, strategy = command.split() 
                    memory_manager.allocate_memory(process, size, strategy)
                except ValueError:
                    print("Usage: allocatememory <process_name> <size_in_KB> <strategy>") 
            else:
                print("Access Denied. Please login.")

        elif command.startswith("freememory "):
            if user_manager.is_authenticated():
                try:
                    _, process = command.split()
                    memory_manager.free_memory(process)
                except ValueError:
                    print("Usage: freememory <process_name>")
            else:
                print("Access Denied. Please login.")

       
        elif command == "help":
            
            print("""MiniOS Commands:

File System:
  mkdir <folder>             - Create real folder
  cd <foldername>            - Change real folder
  ls                         - List real folder contents
  createfile <filename>      - Create real file
  writefile <filename> <text> - Write to real file
  readfile <filename>        - Read real file

Virtual File System:
  mkfolder <name>            - Create virtual folder
  mkfile <name>              - Create virtual file
  cdv <foldername>           - Enter virtual folder
  lsv                        - List virtual contents
  treev                      - Show virtual structure
  back                       - Go back to parent folder

Processes:
  addprocess <name> <burst>  - Add a process
  listprocesses              - Show all processes
  runfcfs                    - Run FCFS scheduler
  resetprocesses             - Clear all processes

Memory:
  addmemory <size>           - Add memory block (in KB)
  showmemory                 - Show memory blocks
  allocatememory <pname> <size> <strategy> - Allocate memory (strategy: firstfit/bestfit)
  freememory <pname>         - Free memory of a process

User Management:
  createuser <username> <pass> - Register new user
  login <username> <pass>    - Log in
  logout                     - Log out
  whoami                     - Show current user

  exit                       - Exit the MiniOS Shell
""")

        else:
            print("Invalid command.")