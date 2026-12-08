# render.ps1 - render every poster size from one template.
#
# Usage:
#   .\assets\render.ps1                  # render everything
#   .\assets\render.ps1 -Variant hero    # render one variant, all sizes
#   .\assets\render.ps1 -NoThumbs        # skip the 216px legibility check
#
# Requires: Google Chrome or Microsoft Edge (both are already installed on this
# machine). No npm, no pip, nothing else.

[CmdletBinding()]
param(
  [string]$Variant = '',
  [switch]$NoThumbs
)

$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'

$RepoRoot = Split-Path -Parent $PSScriptRoot
$Template = Join-Path $PSScriptRoot 'templates\poster.html'
$OutRoot  = Join-Path $PSScriptRoot 'export'
$ThumbDir = Join-Path $OutRoot '_thumbs'

if (-not (Test-Path -LiteralPath $Template)) {
  throw "template not found: $Template"
}

$ChromeCandidates = @(
  'C:\Program Files\Google\Chrome\Application\chrome.exe',
  'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
  'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
  'C:\Program Files\Microsoft\Edge\Application\msedge.exe'
)
$Chrome = $ChromeCandidates | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
if (-not $Chrome) { throw 'no Chrome or Edge found; install one to render posters' }

# name, width, height, where the assets get copied
$Sizes = @(
  @{ Name = 'ig-square';       W = 1080; H = 1080; Use = 'Instagram feed, WhatsApp forward' },
  @{ Name = 'ig-portrait';     W = 1080; H = 1350; Use = 'Instagram feed, higher reach' },
  @{ Name = 'story';           W = 1080; H = 1920; Use = 'Story, status, Reel cover' },
  @{ Name = 'linkedin-feed';   W = 1200; H = 627;  Use = 'LinkedIn post image' },
  @{ Name = 'linkedin-post';   W = 1080; H = 1350; Use = 'LinkedIn portrait / carousel' },
  @{ Name = 'x-post';          W = 1600; H = 900;  Use = 'X / Twitter post' }
)

$Variants = @('hero', 'prizes', 'whatis', 'how', 'countdown', 'clubs')
if ($Variant) {
  if ($Variants -notcontains $Variant) {
    throw "unknown variant '$Variant'. Valid: $($Variants -join ', ')"
  }
  $Variants = @($Variant)
}

# Platform folders that receive a copy of their specific assets.
# The mapping from folder to files lives in $PlatformAssets below.

New-Item -ItemType Directory -Force -Path $OutRoot | Out-Null
if (-not $NoThumbs) { New-Item -ItemType Directory -Force -Path $ThumbDir | Out-Null }

$TemplateUri = 'file:///' + ($Template -replace '\\', '/')
$rendered = 0
$failed = @()

foreach ($v in $Variants) {
  foreach ($s in $Sizes) {
    $file = Join-Path $OutRoot ("{0}-{1}.png" -f $v, $s.Name)
    $uri = "$TemplateUri`?v=$v&w=$($s.W)&h=$($s.H)"

    $chromeArgs = @(
      '--headless', '--disable-gpu', '--hide-scrollbars', '--no-sandbox',
      '--force-device-scale-factor=1',
      "--window-size=$($s.W),$($s.H)",
      "--screenshot=$file",
      $uri
    )

    try {
      # Chrome writes extension-registry noise to stderr on Windows. That is not
      # a failure, so run it with a relaxed error preference and judge success by
      # whether the PNG landed.
      $previous = $ErrorActionPreference
      $ErrorActionPreference = 'Continue'
      & $Chrome @chromeArgs 2>&1 | Out-Null
      $ErrorActionPreference = $previous
      if (Test-Path -LiteralPath $file) {
        $kb = [math]::Round((Get-Item $file).Length / 1KB, 1)
        Write-Host ("  OK   {0,-28} {1,5}x{2,-5} {3,7} KB  {4}" -f "$v-$($s.Name)", $s.W, $s.H, $kb, $s.Use)
        $rendered++
      } else {
        $failed += "$v-$($s.Name)"
        Write-Host ("  FAIL {0}" -f "$v-$($s.Name)") -ForegroundColor Red
      }
    } catch {
      $failed += "$v-$($s.Name)"
      Write-Host ("  FAIL {0} : {1}" -f "$v-$($s.Name)", $_.Exception.Message) -ForegroundColor Red
    }
  }
}

# Thumbnail legibility check: the poster must still read at feed size.
if (-not $NoThumbs) {
  $py = Get-Command python -ErrorAction SilentlyContinue
  if ($py) {
    $squares = Get-ChildItem -LiteralPath $OutRoot -Filter '*-ig-square.png' -File
    foreach ($f in $squares) {
      $thumb = Join-Path $ThumbDir $f.Name
      $code = "from PIL import Image; im=Image.open(r'$($f.FullName)'); im.resize((216,216), Image.LANCZOS).save(r'$thumb')"
      & $py.Source -c $code 2>$null
    }
    Write-Host ("  thumbs written to {0}" -f $ThumbDir)
  } else {
    Write-Host '  (python not found, skipping thumbnails)' -ForegroundColor Yellow
  }
}

# Copy the specific assets each platform's README asks for.
$PlatformAssets = @{
  'unstop'      = @('hero-ig-square', 'prizes-ig-square')
  'devfolio'    = @('hero-ig-square', 'hero-story')
  'devpost'     = @('hero-ig-square', 'whatis-ig-square')
  'techsnap'    = @('hero-ig-square')
  'hack2skill'  = @('hero-ig-square', 'hero-story')
  'hackerearth' = @('hero-ig-square')
}

foreach ($p in $PlatformAssets.Keys) {
  $dir = Join-Path $RepoRoot "platform-registration\$p\posters"
  if (-not (Test-Path -LiteralPath (Join-Path $RepoRoot "platform-registration\$p"))) { continue }
  New-Item -ItemType Directory -Force -Path $dir | Out-Null

  foreach ($asset in $PlatformAssets[$p]) {
    $src = Join-Path $OutRoot "$asset.png"
    if (Test-Path -LiteralPath $src) {
      Copy-Item -LiteralPath $src -Destination (Join-Path $dir "$asset.png") -Force
    }
  }
  Write-Host ("  assets -> platform-registration\{0}\posters" -f $p)
}

Write-Host ''
Write-Host ("Rendered {0} file(s) into {1}" -f $rendered, $OutRoot)
if ($failed.Count -gt 0) {
  Write-Host ("Failed: {0}" -f ($failed -join ', ')) -ForegroundColor Red
  exit 1
}
