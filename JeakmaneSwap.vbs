' Запуск JeakmaneSwap без окна консоли.
' Требуется Python, установленный в PATH (стандартная установка python.org).
' Можно положить ярлык этого файла на рабочий стол или в меню «Пуск».
Set shell = CreateObject("WScript.Shell")
shell.CurrentDirectory = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)

On Error Resume Next
shell.Run "pythonw.exe main.py", 0, False
If Err.Number <> 0 Then
    Err.Clear
    ' запасной вариант: лаунчер pyw (идёт с Python для Windows)
    shell.Run "pyw.exe main.py", 0, False
End If
If Err.Number <> 0 Then
    MsgBox "Не найден pythonw.exe. Установите Python (python.org) " & _
           "или пропишите полный путь к pythonw.exe в этом файле.", _
           vbExclamation, "JeakmaneSwap"
End If
