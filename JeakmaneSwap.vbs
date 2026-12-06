' Запуск JeakmaneSwap без окна консоли.
' Можно положить ярлык этого файла на рабочий стол или в меню «Пуск».
Set shell = CreateObject("WScript.Shell")
shell.CurrentDirectory = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
shell.Run """C:\Users\hulca\AppData\Local\Programs\Python\Python313\pythonw.exe"" main.py", 0, False
