param(
    [string]$Action = "upgrade",
    [string]$Target = "head"
)

$python = Join-Path $PSScriptRoot "venv\Scripts\python.exe"
if (-Not (Test-Path $python)) {
    Write-Error "Python executable not found at $python"
    exit 1
}

switch ($Action.ToLower()) {
    "upgrade" {
        & $python -m alembic upgrade $Target
        break
    }
    "downgrade" {
        & $python -m alembic downgrade $Target
        break
    }
    "revision" {
        & $python -m alembic revision --autogenerate -m $Target
        break
    }
    default {
        Write-Error "Unknown action: $Action. Use upgrade, downgrade, or revision."
        exit 1
    }
}
