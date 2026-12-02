# Local Windows entry point. The project's .env takes precedence over inherited
# variables (for example a global DEBUG=release that Pydantic cannot parse).
$ErrorActionPreference = 'Stop'
$backendPath = Join-Path $PSScriptRoot '../backend'
$pythonPath = Join-Path $backendPath '.venv/Scripts/python.exe'
if (!(Test-Path -LiteralPath $pythonPath)) {
    throw 'Falta backend/.venv. Crear el entorno e instalar backend/requirements.txt.'
}
if (!(Test-Path -LiteralPath (Join-Path $backendPath '.env'))) {
    throw 'Falta backend/.env. Preparar el entorno segun docs/AUTH_OPERATIONS.md.'
}
Push-Location $backendPath
try {
    & $pythonPath -m dotenv -f .env run --override -- $pythonPath -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000 --no-proxy-headers
    if ($LASTEXITCODE -ne 0) {
        throw "La API termino con codigo $LASTEXITCODE."
    }
} finally {
    Pop-Location
}
