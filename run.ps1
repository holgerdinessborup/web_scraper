Set-Location $PSScriptRoot

$PythonExe = 'C:\Users\holge\AppData\Local\Microsoft\WindowsApps\python3.13.exe'
$VenvPython = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'

if (-not (Test-Path $VenvPython)) {
    & $PythonExe -m venv .venv
}

& $VenvPython -m pip install -r requirements.txt
& $VenvPython -m streamlit run app.py
