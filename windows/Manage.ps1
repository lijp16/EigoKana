#Requires -Version 5.1
[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [ValidateSet('Install', 'Uninstall')]
    [string]$Action,
    [string]$TestProfile,
    [switch]$Preview,
    [switch]$NoOpen
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Find-DictionaryTool {
    $x86 = [Environment]::GetEnvironmentVariable('ProgramFiles(x86)')
    foreach ($base in @($x86, $env:ProgramW6432, $env:ProgramFiles)) {
        if ($base) {
            $tool = Join-Path $base 'Google\Google Japanese Input\GoogleIMEJaTool.exe'
            if ([IO.File]::Exists($tool)) { return $tool }
        }
    }
}

function Update-UserDictionary([string]$Directory, [string]$Words) {
    $db = Join-Path $Directory 'user_dictionary.db'
    # Match the editor's process mutex from the initial read through replacement.
    try {
        $lock = [IO.FileStream]::new("$db.lock", [IO.FileMode]::CreateNew,
            [IO.FileAccess]::Write, [IO.FileShare]::None, 1, [IO.FileOptions]::DeleteOnClose)
    } catch {
        throw 'Cannot lock the dictionary. Close Dictionary Tool and Word Register, then try again.'
    }
    try {
        $exists = [IO.File]::Exists($db)
        [byte[]]$before = @()
        if ($exists) {
            $file = [IO.FileInfo]::new($db)
            if ($file.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                throw 'The dictionary is a link. Please use the manual import method.'
            }
            if ($file.Length -ge 256MB) {
                throw 'The dictionary exceeds the supported size. Use Dictionary Tool to check it.'
            }
            $before = [IO.File]::ReadAllBytes($db)
        }
        [int]$count = 0
        $after = [EigoKana.DictionaryStore]::Edit($before, $Words, [ref]$count)
        if ($null -eq $after) {
            if ($Action -eq 'Install') {
                Write-Host "EigoKana is already installed ($count entries)."
            } else {
                Write-Host 'EigoKana is already absent.'
            }
            return $false
        }
        if ($after.Length -ge 256MB) { throw 'The updated dictionary would be too large.' }
        if ($Preview) {
            Write-Host "Preview only. $Action would change the dictionary at $db"
            return $false
        }

        $temp = "$db.$([guid]::NewGuid().ToString('N')).tmp"
        try {
            $stream = [IO.FileStream]::new($temp, [IO.FileMode]::CreateNew)
            try {
                $stream.Write($after, 0, $after.Length)
                $stream.Flush($true)
            } finally {
                $stream.Dispose()
            }
            if ($exists) {
                $backupDir = Join-Path $Directory 'EigoKana-backups'
                [void][IO.Directory]::CreateDirectory($backupDir)
                $stamp = Get-Date -Format 'yyyyMMdd-HHmmss-fffffff'
                $backup = Join-Path $backupDir "before-$Action-$stamp.db"
                [IO.File]::Replace($temp, $db, $backup)
                Write-Host "Previous database saved to $backup"
            } else {
                [IO.File]::Move($temp, $db)
            }
        } finally {
            if ([IO.File]::Exists($temp)) { [IO.File]::Delete($temp) }
        }
        if ($Action -eq 'Install') {
            Write-Host "Installed EigoKana ($count entries). Try icecream + Space in Hiragana mode."
        } else {
            Write-Host 'Uninstalled EigoKana.'
        }
        return $true
    } finally {
        $lock.Dispose()
    }
}

try {
    $tool = $null
    if ($PSBoundParameters.ContainsKey('TestProfile')) {
        if ([string]::IsNullOrWhiteSpace($TestProfile)) { throw 'TestProfile cannot be empty.' }
        $directory = [IO.Path]::GetFullPath($TestProfile)
        Write-Host "Test profile at $directory"
    } else {
        $directory = Join-Path $env:USERPROFILE 'AppData\LocalLow\Google\Google Japanese Input'
        $tool = Find-DictionaryTool
        if ($Action -eq 'Install' -and !$tool) {
            throw 'Google Japanese Input for Windows was not found. You can import EigoKana.txt manually.'
        }
    }
    if (![IO.Directory]::Exists($directory)) {
        if ($Action -eq 'Uninstall') {
            Write-Host 'No dictionary profile found.'
            exit 0
        }
        throw 'Open Google Japanese Input once to initialize your user profile, then retry.'
    }
    $words = ''
    if ($Action -eq 'Install') {
        $words = Join-Path (Split-Path $PSScriptRoot -Parent) 'EigoKana.txt'
        if (![IO.File]::Exists($words)) { throw 'Extract the whole ZIP first. EigoKana.txt is missing.' }
    }
    $source = Join-Path $PSScriptRoot 'DictionaryStore.cs'
    if (-not ('EigoKana.DictionaryStore' -as [type])) {
        Add-Type -TypeDefinition ([IO.File]::ReadAllText($source))
    }
    $changed = Update-UserDictionary $directory $words
    if ($changed -and $tool -and !$NoOpen) {
        Write-Host 'Close the Google Dictionary Tool window to apply the change.'
        try {
            Start-Process -FilePath $tool -ArgumentList '--mode=dictionary_tool' -WorkingDirectory (Split-Path $tool -Parent)
        } catch {
            Write-Warning 'Open and close Google Dictionary Tool to apply the change.'
        }
    } elseif ($changed -and !$TestProfile) {
        Write-Host 'Open and close Google Dictionary Tool to apply the change.'
    }
} catch {
    [Console]::Error.WriteLine("EigoKana: " + $_.Exception.GetBaseException().Message)
    exit 1
}
