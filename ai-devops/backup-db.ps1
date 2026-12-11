# PowerShell 7+, Windows/macOS/Linux; wymaga mysqldump w PATH.
[CmdletBinding()]
param(
    [string]$Database = 'app_database',
    [string]$BackupDir = (Join-Path $PWD 'backups'),
    [string]$User = 'root'
)
$ErrorActionPreference = 'Stop'
$process = $null
$raw = $null
$gzip = $null
$created = $false
$filename = $null
try {
    $directory = New-Item -ItemType Directory -Force -Path $BackupDir
    $filename = Join-Path $directory.FullName ("{0}_{1}_{2}.sql.gz" -f $Database, (Get-Date -Format 'yyyyMMdd_HHmmss'), ([guid]::NewGuid().ToString('N')))
    $start = [System.Diagnostics.ProcessStartInfo]::new()
    $start.FileName = 'mysqldump'
    $start.UseShellExecute = $false
    $start.RedirectStandardOutput = $true
    # stderr pozostaje w terminalu, aby klient mógł zapytać o hasło.
    foreach ($arg in @('-u', $User, '-p', '--', $Database)) { $start.ArgumentList.Add($arg) }
    $raw = [System.IO.File]::Open($filename, [System.IO.FileMode]::CreateNew)
    $created = $true
    $gzip = [System.IO.Compression.GZipStream]::new($raw, [System.IO.Compression.CompressionLevel]::Optimal, $true)
    $process = [System.Diagnostics.Process]::Start($start)
    $process.StandardOutput.BaseStream.CopyTo($gzip)
    $process.WaitForExit()
    if ($process.ExitCode -ne 0) { throw "mysqldump zakończył się kodem $($process.ExitCode)" }
    $gzip.Dispose(); $gzip = $null
    $raw.Dispose(); $raw = $null
    Write-Output "Backup zakończony sukcesem: $filename"
} catch {
    if ($gzip) { $gzip.Dispose(); $gzip = $null }
    if ($raw) { $raw.Dispose(); $raw = $null }
    if ($created -and $filename -and (Test-Path -LiteralPath $filename)) { Remove-Item -LiteralPath $filename }
    Write-Error -ErrorAction Continue "Błąd backupu: $($_.Exception.Message)"
    exit 1
} finally {
    if ($gzip) { $gzip.Dispose() }
    if ($raw) { $raw.Dispose() }
    if ($process) { $process.Dispose() }
}
