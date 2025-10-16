#!/usr/bin/env python3
import sys
import platform
import subprocess
import os

def main():
    #1. Версия python
    print(f"Python version: {sys.version}")
    
    #2. Информация об ОС
    os_info = f"{platform.system()} {platform.release()} ({platform.machine()})"
    distro = subprocess.getoutput("cat /etc/os-release | grep PRETTY_NAME | cut -d'=' -f2 | tr -d '\"'")
    print(f"OS: {distro} ({os_info})")
    
    #3. Создать папку reports
    os.makedirs("reports", exist_ok=True)
    
    #4. Сохранить pip freeze в файл
    packages = subprocess.getoutput("pip freeze")
    with open("reports/installed_packages.txt", "w") as f:
        f.write(packages)
        
    print("Environment check completed.")
    print("Report saved to: reports/installed_packages.txt")
    
if __name__=="__main__":
    main()