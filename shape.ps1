# ============================================================
# shape.ps1 (ptat-monitor)
# ============================================================
# WHY: Print the repository file shape during review without requiring Unix tools.

Get-ChildItem -Recurse -File |
    Where-Object { $_.FullName -notmatch "\\.git\\|\\.venv\\|\\site\\|\\__pycache__\\" } |
    ForEach-Object { $_.FullName.Replace((Get-Location).Path + [System.IO.Path]::DirectorySeparatorChar, ".\") } |
    Sort-Object
