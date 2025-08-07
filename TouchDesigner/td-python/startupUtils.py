import sys

external_python:str = f"{project.folder}/ext-python/.venv/Lib/site-packages"


def check_path():
    show_path_contents()
    print("\n")

    if external_python not in sys.path:
        print("adding external python to path")
        sys.path.append(external_python)
        print("\n")
        print("updated path contents")
        show_path_contents()
    
def show_path_contents():
    print("current dirs on path -----")
    for each in sys.path:
        print(each)
        