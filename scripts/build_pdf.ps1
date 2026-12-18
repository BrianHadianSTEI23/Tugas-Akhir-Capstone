# Build script untuk Proposal Capstone Utama (MiKTeX / Windows)
# Menghasilkan: 13523048_13523093_Proposal_Capstone_Utama.pdf
$ErrorActionPreference = "Stop"
$RootDir = Split-Path -Parent $PSScriptRoot
Push-Location $RootDir
try {
    $Job = "13523048_13523093_Proposal_Capstone_Utama"
    Write-Host "[1/4] pdflatex pass 1..."
    pdflatex -interaction=nonstopmode "$Job.tex" | Out-Null
    Write-Host "[2/4] biber..."
    biber "$Job" | Out-Null
    Write-Host "[3/4] pdflatex pass 2..."
    pdflatex -interaction=nonstopmode "$Job.tex" | Out-Null
    Write-Host "[4/4] pdflatex pass 3..."
    pdflatex -interaction=nonstopmode "$Job.tex" | Out-Null

    if (Test-Path "$Job.pdf") {
        $size = (Get-Item "$Job.pdf").Length
        Write-Host "BUILD SUKSES: $Job.pdf ($size bytes)"
    } else {
        throw "BUILD GAGAL: $Job.pdf tidak ditemukan."
    }

    # Ringkasan peringatan dari log
    $log = Get-Content "$Job.log" -Raw
    $undefCit = ([regex]::Matches($log, "Citation .* undefined")).Count
    $undefRef = ([regex]::Matches($log, "Reference .* undefined")).Count
    $overfull = ([regex]::Matches($log, "Overfull \\hbox")).Count
    Write-Host "Audit Log -> Undefined citations: $undefCit | Undefined refs: $undefRef | Overfull hbox: $overfull"
} finally {
    Pop-Location
}
