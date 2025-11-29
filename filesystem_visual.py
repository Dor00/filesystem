import json
import os
from graphviz import Digraph
import tempfile
import webbrowser

class AdvancedFileSystem:
    def __init__(self):
        self.root = {  # Nodo raíz (diccionario anidado)
            "type": "dir",
            "perms": "rwx",
            "children": {} 
        }
        self.current_path = []
        self.viz_counter = 0  # Contador para versiones de visualización

    def _get_node_from_path(self, path):
        """
        Navega y devuelve el nodo (diccionario) y su ruta canónica (lista).
        Maneja rutas absolutas ('/a/b') y relativas ('../b/c').
        """
        if path.startswith("/"):
            parts = [p for p in path.split("/") if p]
            traversal_path = []
            current_node = self.root
        else:
            parts = [p for p in path.split("/") if p]
            traversal_path = self.current_path[:]
            
            current_node = self.root
            for folder in self.current_path:
                current_node = current_node["children"][folder]

        for part in parts:
            if part == ".":
                continue
            elif part == "..":
                if traversal_path:
                    traversal_path.pop()
                    current_node = self.root
                    for folder in traversal_path:
                        current_node = current_node["children"][folder]
            else:
                if "children" in current_node and part in current_node["children"]:
                    if "x" not in current_node["perms"]:
                        raise PermissionError(f"Permiso denegado: no se puede atravesar '{part}'")
                    
                    current_node = current_node["children"][part]
                    traversal_path.append(part)
                else:
                    return None, None

        return current_node, traversal_path

    def _get_parent_and_name(self, path):
        """Separa una ruta en (nodo_padre, nombre_final)."""
        if "/" not in path:
            node, _ = self._get_node_from_path(".")
            return node, path
        
        if path.endswith("/"): path = path[:-1]
        parent_path, name = os.path.split(path)
        
        if not parent_path and path.startswith("/"): 
             return self.root, name

        parent_node, _ = self._get_node_from_path(parent_path or ".")
        return parent_node, name

    def _generate_tree_visualization(self, operation=""):
        """Genera y muestra una visualización del árbol de directorios"""
        self.viz_counter += 1
        
        # Crear gráfico
        dot = Digraph(comment=f'File System Tree - Operation: {operation}')
        dot.attr(rankdir='TB', size='12,8')
        dot.attr('node', shape='folder', style='filled', color='lightblue2')
        
        # Función recursiva para agregar nodos
        def add_nodes(node, path="", parent_name=None):
            if not path:
                node_name = "root"
                node_label = '''<
                    <TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0">
                    <TR><TD COLSPAN="2"><B>ROOT</B></TD></TR>
                    <TR><TD><I>Type:</I></TD><TD>dir</TD></TR>
                    <TR><TD><I>Perms:</I></TD><TD>{perms}</TD></TR>
                    <TR><TD><I>Children:</I></TD><TD>{children_count}</TD></TR>
                    </TABLE>
                >'''.format(perms=node["perms"], children_count=len(node["children"]))
                dot.node(node_name, label=node_label)
                current_parent = node_name
            else:
                node_name = path.replace("/", "_")
                node_type = "dir" if node["type"] == "dir" else "file"
                color = "lightblue2" if node_type == "dir" else "lightcoral"
                shape = "folder" if node_type == "dir" else "note"
                
                if node_type == "dir":
                    node_label = '''<
                        <TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0">
                        <TR><TD COLSPAN="2"><B>{name}</B></TD></TR>
                        <TR><TD><I>Type:</I></TD><TD>dir</TD></TR>
                        <TR><TD><I>Perms:</I></TD><TD>{perms}</TD></TR>
                        <TR><TD><I>Children:</I></TD><TD>{children_count}</TD></TR>
                        <TR><TD><I>Path:</I></TD><TD>{full_path}</TD></TR>
                        </TABLE>
                    >'''.format(
                        name=os.path.basename(path),
                        perms=node["perms"],
                        children_count=len(node["children"]),
                        full_path=path
                    )
                else:
                    content_preview = node.get("content", "")[:20] + "..." if len(node.get("content", "")) > 20 else node.get("content", "")
                    node_label = '''<
                        <TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0">
                        <TR><TD COLSPAN="2"><B>{name}</B></TD></TR>
                        <TR><TD><I>Type:</I></TD><TD>file</TD></TR>
                        <TR><TD><I>Perms:</I></TD><TD>{perms}</TD></TR>
                        <TR><TD><I>Size:</I></TD><TD>{size} chars</TD></TR>
                        <TR><TD><I>Content:</I></TD><TD>{content}</TD></TR>
                        <TR><TD><I>Path:</I></TD><TD>{full_path}</TD></TR>
                        </TABLE>
                    >'''.format(
                        name=os.path.basename(path),
                        perms=node["perms"],
                        size=len(node.get("content", "")),
                        content=content_preview,
                        full_path=path
                    )
                
                dot.node(node_name, label=node_label, shape=shape, color=color)
                dot.edge(parent_name, node_name)
                current_parent = node_name
            
            # Recursivamente agregar hijos
            if node["type"] == "dir" and "children" in node:
                for child_name, child_node in node["children"].items():
                    child_path = f"{path}/{child_name}" if path else child_name
                    add_nodes(child_node, child_path, current_parent)
        
        # Empezar a construir el árbol desde la raíz
        add_nodes(self.root)
        
        # Agregar nodo para el directorio actual
        current_dir_path = "/" + "/".join(self.current_path) if self.current_path else "/"
        dot.node("current", 
                label=f'''<
                    <TABLE BORDER="2" CELLBORDER="0" CELLSPACING="0" BGCOLOR="lightgreen">
                    <TR><TD><B>Current Directory:</B></TD></TR>
                    <TR><TD>{current_dir_path}</TD></TR>
                    </TABLE>
                >''',
                shape="box", style="filled")
        
        # Guardar y mostrar
        filename = f"fs_tree_{self.viz_counter:03d}"
        dot.render(filename, format='png', cleanup=True, view=True)
        
        print(f"🌳 Visualización generada: {filename}.png")
        print(f"📁 Directorio actual: {current_dir_path}")
        print(f"🔢 Operación: {operation}\n")

    # --- Comandos modificados para incluir visualización ---

    def mkdir(self, path):
        try:
            parent, name = self._get_parent_and_name(path)
            if not parent:
                print(f"Error: Ruta no válida.")
                return

            if "w" not in parent["perms"]:
                print(f"Error: Permiso denegado (escritura) en directorio padre.")
                return

            if name in parent["children"]:
                print(f"Error: '{name}' ya existe.")
            else:
                parent["children"][name] = {
                    "type": "dir",
                    "perms": "rwx",
                    "children": {}
                }
                print(f"Directorio '{name}' creado.")
                self._generate_tree_visualization(f"mkdir {path}")
        except Exception as e:
            print(f"Error: {e}")

    def touch(self, path, content=""):
        try:
            parent, name = self._get_parent_and_name(path)
            if not parent: return

            if "w" not in parent["perms"]:
                print("Error: Permiso de escritura denegado.")
                return

            if name in parent["children"]:
                node = parent["children"][name]
                if "w" in node["perms"]:
                    node["content"] = content
                    print(f"Archivo '{name}' sobrescrito.")
                else:
                    print(f"Error: El archivo '{name}' es de solo lectura.")
            else:
                parent["children"][name] = {
                    "type": "file",
                    "perms": "rw",
                    "content": content
                }
                print(f"Archivo '{name}' creado.")
            self._generate_tree_visualization(f"touch {path}")
        except Exception as e:
            print(f"Error: {e}")

    def ls(self, path="."):
        node, _ = self._get_node_from_path(path)
        if not node:
            print("Error: Ruta no encontrada.")
            return

        if "r" not in node["perms"]:
            print("Error: Permiso de lectura denegado.")
            return

        if node["type"] == "file":
            print(f"{path} (Archivo)")
            return

        print(f"Contenidos de {path}:")
        for name, data in node["children"].items():
            tipo = "DIR " if data["type"] == "dir" else "FILE"
            perms = data["perms"].ljust(3)
            print(f"[{tipo}] [{perms}] {name}")

    def cd(self, path):
        try:
            node, new_path_list = self._get_node_from_path(path)
            if node and node["type"] == "dir":
                if "x" in node["perms"]:
                    self.current_path = new_path_list
                    print(f"Cambiado a directorio: /{'/'.join(self.current_path)}")
                    self._generate_tree_visualization(f"cd {path}")
                else:
                    print("Error: Permiso denegado (x) para entrar.")
            elif node:
                print(f"Error: '{path}' no es un directorio.")
            else:
                print(f"Error: Ruta no encontrada.")
        except Exception as e:
            print(f"Error: {e}")

    def cat(self, path):
        try:
            node, _ = self._get_node_from_path(path)
            if node and node["type"] == "file":
                if "r" in node["perms"]:
                    print(f"--- {path} ---")
                    print(node["content"])
                else:
                    print("Error: Archivo protegido (sin permiso de lectura).")
            elif node:
                print(f"Error: '{path}' es un directorio.")
            else:
                print("Error: Archivo no encontrado.")
        except Exception as e:
            print(f"Error: {e}")

    def chmod(self, path, mode):
        """Cambia los permisos."""
        try:
            node, _ = self._get_node_from_path(path)
            if not node:
                print("Error: Ruta no encontrada.")
                return
            
            node["perms"] = mode
            print(f"Permisos de '{path}' cambiados a '{mode}'.")
            self._generate_tree_visualization(f"chmod {mode} {path}")
        except Exception as e:
            print(f"Error: {e}")

    def pwd(self):
        path = "/" + "/".join(self.current_path)
        print(path)
        return path

    def show_tree(self):
        """Comando explícito para mostrar el árbol"""
        self._generate_tree_visualization("show_tree")

    # --- Persistencia ---
    def save(self):
        with open("fs_adv.json", "w") as f:
            json.dump(self.root, f, indent=4)
        print("Sistema guardado en fs_adv.json")
        self._generate_tree_visualization("save")

    def load(self):
        if os.path.exists("fs_adv.json"):
            with open("fs_adv.json", "r") as f:
                self.root = json.load(f)
            self.current_path = []
            print("Sistema cargado.")
            self._generate_tree_visualization("load")

if __name__ == "__main__":
    # Instalar graphviz primero: pip install graphviz   
    
    fs = AdvancedFileSystem()
    print("=== 🌳 SISTEMA DE ARCHIVOS CON VISUALIZACIÓN DINÁMICA ===")
    print("📋 Comandos: mkdir, touch, ls, cd, cat, chmod, pwd, save, load, tree")
    print("🌲 Cada operación generará una visualización del árbol")
    print("📊 Los archivos PNG se guardarán automáticamente\n")
    
    # Mostrar árbol inicial
    fs._generate_tree_visualization("INICIO")

    while True:
        try:
            path_str = "/" + "/".join(fs.current_path)
            cmd_input = input(f"user:[{path_str}]$ ").strip().split()
        except EOFError: 
            break
        
        if not cmd_input: 
            continue
        
        cmd = cmd_input[0]
        args = cmd_input[1:]

        if cmd == "exit": 
            break
        elif cmd == "mkdir" and args: 
            fs.mkdir(args[0])
        elif cmd == "touch" and args: 
            fs.touch(args[0], " ".join(args[1:]))
        elif cmd == "ls": 
            fs.ls(args[0] if args else ".")
        elif cmd == "cd" and args: 
            fs.cd(args[0])
        elif cmd == "cat" and args: 
            fs.cat(args[0])
        elif cmd == "chmod" and len(args) == 2: 
            fs.chmod(args[1], args[0])
        elif cmd == "pwd": 
            fs.pwd()
        elif cmd == "save": 
            fs.save()
        elif cmd == "load": 
            fs.load()
        elif cmd == "tree": 
            fs.show_tree()
        else: 
            print("Comando desconocido o error de sintaxis.")