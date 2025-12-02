import os
import ast
import sys

def get_imports(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        try:
            tree = ast.parse(f.read(), filename=file_path)
        except SyntaxError:
            return set()

    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name.split('.')[0])
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.add(node.module.split('.')[0])
    return imports

def get_std_libs():
    # Common std libs
    return {
        'abc', 'argparse', 'ast', 'asyncio', 'base64', 'binascii', 'bisect', 'builtins',
        'calendar', 'collections', 'concurrent', 'contextlib', 'copy', 'csv', 'ctypes',
        'dataclasses', 'datetime', 'decimal', 'difflib', 'dis', 'email', 'enum',
        'errno', 'faulthandler', 'fcntl', 'fnmatch', 'functools', 'gc', 'glob',
        'gzip', 'hashlib', 'heapq', 'hmac', 'html', 'http', 'importlib', 'inspect',
        'io', 'ipaddress', 'itertools', 'json', 'keyword', 'lib2to3', 'linecache',
        'locale', 'logging', 'lzma', 'math', 'mmap', 'modulefinder', 'multiprocessing',
        'netrc', 'numbers', 'operator', 'os', 'pathlib', 'pickle', 'pkgutil',
        'platform', 'plistlib', 'pprint', 'profile', 'pstats', 'py_compile', 'queue',
        'quopri', 'random', 're', 'reprlib', 'resource', 'rlcompleter', 'runpy',
        'sched', 'secrets', 'select', 'selectors', 'shelve', 'shlex', 'shutil',
        'signal', 'site', 'smtplib', 'socket', 'socketserver', 'sqlite3', 'ssl',
        'stat', 'statistics', 'string', 'struct', 'subprocess', 'sunau', 'symbol',
        'symtable', 'sys', 'sysconfig', 'tabnanny', 'tarfile', 'telnetlib', 'tempfile',
        'termios', 'textwrap', 'threading', 'time', 'timeit', 'tkinter', 'token',
        'tokenize', 'trace', 'traceback', 'tracemalloc', 'tty', 'types', 'typing',
        'unicodedata', 'unittest', 'urllib', 'uu', 'uuid', 'venv', 'warnings',
        'wave', 'weakref', 'webbrowser', 'wsgiref', 'xdrlib', 'xml', 'xmlrpc',
        'zipapp', 'zipfile', 'zipimport', 'zlib', 'zoneinfo'
    }

def main():
    root_dir = r"d:\more ML\Wan2.2"
    
    # Declared dependencies (normalized names)
    declared = {
        'torch', 'torchvision', 'torchaudio', 'cv2', 'diffusers', 'transformers', 
        'tokenizers', 'accelerate', 'tqdm', 'imageio', 'easydict', 'ftfy', 
        'dashscope', 'numpy', 'einops', 'decord', 'peft', 'onnxruntime', 
        'pandas', 'matplotlib', 'sam2', 'loguru', 'sentencepiece', 'whisper', 
        'hyperpyyaml', 'inflect', 'wetext', 'omegaconf', 'conformer', 'hydra', 
        'lightning', 'rich', 'gdown', 'wget', 'pyarrow', 'pyworld', 'librosa', 
        'modelscope', 'git', 'wan', 'flask', 'gradio', 'packaging', 'requests', 'PIL'
    }
    
    # Map import names to package names if different
    import_map = {
        'PIL': 'Pillow',
        'sklearn': 'scikit-learn',
        'yaml': 'PyYAML',
        'cv2': 'opencv-python',
        'git': 'GitPython',
        'hydra': 'hydra-core',
        'lightning': 'lightning',
        'whisper': 'openai-whisper'
    }

    # Add mapped declared names
    declared.update(import_map.values())

    std_libs = get_std_libs()
    
    all_imports = set()
    for root, dirs, files in os.walk(root_dir):
        if 'site-packages' in root or '.git' in root:
            continue
        for file in files:
            if file.endswith('.py'):
                file_path = os.path.join(root, file)
                all_imports.update(get_imports(file_path))

    missing = []
    for imp in all_imports:
        if imp in std_libs:
            continue
        if imp in declared:
            continue
        # Check mapped name
        pkg_name = import_map.get(imp, imp)
        if pkg_name in declared:
            continue
            
        missing.append(imp)

    print("Potential missing dependencies:")
    for m in sorted(missing):
        print(f"- {m}")

if __name__ == "__main__":
    main()
