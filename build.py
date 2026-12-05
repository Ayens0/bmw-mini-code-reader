from pathlib import Path
import subprocess, sys, shutil
root=Path(__file__).resolve().parent
subprocess.run([sys.executable,"-m","PyInstaller","--noconfirm","--onefile","--windowed","--name","VO-配置查询","--version-file",str(root/"version-info.txt"),"--add-data",str(root/"library.json")+";.",str(root/"app.py")],cwd=root,check=True)
shutil.copyfile(root/"dist"/"VO-配置查询.exe",root/"dist"/"VO-配置查询_English.exe")
