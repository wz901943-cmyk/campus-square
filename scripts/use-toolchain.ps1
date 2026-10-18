param([Parameter(Mandatory=$true)][string]$ToolsRoot)
$ErrorActionPreference = 'Stop'
$taskToolRoot = (Resolve-Path -LiteralPath $ToolsRoot).Path
foreach ($relativeTool in @('bin/uv.exe','node/node.exe','python/python.exe','flutter-sdk/bin/flutter.bat')) {
  if (-not (Test-Path -LiteralPath (Join-Path $taskToolRoot $relativeTool))) { throw "Missing tool: $relativeTool" }
}
$nodeVersion = (& (Join-Path $taskToolRoot 'node/node.exe') --version).Trim()
if ($nodeVersion -ne 'v24.22.0') { throw "Unexpected Node: $nodeVersion" }
$env:PATH = (Join-Path $taskToolRoot 'bin') + ';' + (Join-Path $taskToolRoot 'node') + ';' + (Join-Path $taskToolRoot 'flutter-sdk/bin') + ';' + $env:PATH
$env:UV_PYTHON = Join-Path $taskToolRoot 'python/python.exe'
$env:UV_CACHE_DIR = Join-Path $taskToolRoot 'uv-cache'
$env:npm_config_cache = Join-Path $taskToolRoot 'npm-cache'
$env:PUB_CACHE = Join-Path $taskToolRoot 'pub-cache'
$env:ANDROID_HOME = Join-Path $taskToolRoot 'android-sdk'
$env:ANDROID_USER_HOME = Join-Path $taskToolRoot 'android-user'
$env:GRADLE_USER_HOME = Join-Path $taskToolRoot 'gradle-cache'
$env:FLUTTER_SUPPRESS_ANALYTICS = 'true'
$env:DART_SUPPRESS_ANALYTICS = 'true'
Write-Output 'Task toolchain selected for this PowerShell session; system PATH and proxy unchanged.'
