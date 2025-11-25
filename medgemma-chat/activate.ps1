# Script for activating Medgemma Chat project
# Checks dependencies and starts all services

param(
    [switch]$Docker,
    [switch]$Native,
    [switch]$Help
)

$ErrorActionPreference = "Stop"

function Show-Help {
    Write-Host ""
    Write-Host "Usage: .\activate.ps1 [options]"
    Write-Host ""
    Write-Host "Options:"
    Write-Host "    -Docker      Run project via Docker Compose (default)"
    Write-Host "    -Native      Run project natively (requires uv and bun)"
    Write-Host "    -Help        Show this help"
    Write-Host ""
    Write-Host "Examples:"
    Write-Host "    .\activate.ps1              # Run via Docker"
    Write-Host "    .\activate.ps1 -Docker      # Run via Docker"
    Write-Host "    .\activate.ps1 -Native      # Native run"
}

function Test-Command {
    param([string]$Command)
    $null = Get-Command $Command -ErrorAction SilentlyContinue
    return $?
}

function Start-Native {
    Write-Host ""
    Write-Host "=== Native project startup ===" -ForegroundColor Cyan
    
    # Check dependencies
    Write-Host ""
    Write-Host "Checking dependencies..." -ForegroundColor Yellow
    
    if (-not (Test-Command "uv")) {
        Write-Host "ERROR: uv is not installed!" -ForegroundColor Red
        Write-Host "Install uv: https://docs.astral.sh/uv/" -ForegroundColor Yellow
        exit 1
    }
    
    if (-not (Test-Command "bun")) {
        Write-Host "ERROR: bun is not installed!" -ForegroundColor Red
        Write-Host "Install bun: https://bun.com/" -ForegroundColor Yellow
        exit 1
    }
    
    Write-Host "All dependencies installed!" -ForegroundColor Green
    
    # Check .env files
    Write-Host ""
    Write-Host "Checking configuration files..." -ForegroundColor Yellow
    $frontEnv = Join-Path "front" ".env"
    $storageEnv = Join-Path (Join-Path "services" "storage") ".env"
    $medgemmaEnv = Join-Path (Join-Path "services" "medgemma") ".env"
    $gatewayEnv = Join-Path (Join-Path "services" "gateway") ".env"
    
    $missingFiles = @()
    if (-not (Test-Path $frontEnv)) {
        $missingFiles += $frontEnv
    }
    if (-not (Test-Path $storageEnv)) {
        $missingFiles += $storageEnv
    }
    if (-not (Test-Path $medgemmaEnv)) {
        $missingFiles += $medgemmaEnv
    }
    if (-not (Test-Path $gatewayEnv)) {
        $missingFiles += $gatewayEnv
    }
    
    if ($missingFiles.Length -gt 0) {
        Write-Host "WARNING: Missing .env files:" -ForegroundColor Yellow
        foreach ($file in $missingFiles) {
            Write-Host "  - $file" -ForegroundColor Yellow
        }
        Write-Host ""
        Write-Host "Create them before starting!" -ForegroundColor Yellow
        $continue = Read-Host "Continue without them? (y/n)"
        if ($continue -ne "y") {
            exit 1
        }
    }
    
    # Check and validate .env files configuration
    Write-Host ""
    Write-Host "Validating .env configuration..." -ForegroundColor Yellow
    
    # Check HUGGING_FACE_TOKEN in medgemma .env file
    if (Test-Path $medgemmaEnv) {
        Write-Host "Checking Hugging Face token..." -ForegroundColor Yellow
        $envContent = Get-Content $medgemmaEnv -Raw
        if ($envContent -notmatch "HUGGING_FACE_TOKEN\s*=" -or $envContent -match "HUGGING_FACE_TOKEN\s*=\s*$" -or $envContent -match "HUGGING_FACE_TOKEN\s*=\s*''" -or $envContent -match "HUGGING_FACE_TOKEN\s*=\s*`"`"") {
            Write-Host ""
            Write-Host "WARNING: HUGGING_FACE_TOKEN is missing or empty in medgemma .env file!" -ForegroundColor Red
            Write-Host "The medgemma service requires a valid Hugging Face token to work." -ForegroundColor Yellow
            Write-Host ""
            Write-Host "To fix this:" -ForegroundColor Yellow
            Write-Host "1. Get your token from: https://huggingface.co/settings/tokens" -ForegroundColor Cyan
            Write-Host "2. Add the following line to: $medgemmaEnv" -ForegroundColor Cyan
            Write-Host "   HUGGING_FACE_TOKEN=your_token_here" -ForegroundColor Cyan
            Write-Host ""
            $continue = Read-Host "Continue anyway? (y/n)"
            if ($continue -ne "y") {
                exit 1
            }
        } else {
            Write-Host "Hugging Face token found in medgemma .env" -ForegroundColor Green
        }
        
        # Check medgemma port (should be 6970)
        if ($envContent -notmatch "PORT\s*=\s*6970") {
            Write-Host ""
            Write-Host "WARNING: Medgemma port should be 6970!" -ForegroundColor Yellow
            Write-Host "Current configuration may use wrong port. Expected: PORT=6970" -ForegroundColor Yellow
            Write-Host "Add or update in medgemma .env:" -ForegroundColor Cyan
            Write-Host "   PORT=6970" -ForegroundColor Cyan
        }
    }
    
    # Check storage port (should be 6969)
    if (Test-Path $storageEnv) {
        $storageContent = Get-Content $storageEnv -Raw
        if ($storageContent -notmatch "PORT\s*=\s*6969") {
            Write-Host ""
            Write-Host "WARNING: Storage port should be 6969!" -ForegroundColor Yellow
            Write-Host "Current configuration may use wrong port. Expected: PORT=6969" -ForegroundColor Yellow
            Write-Host "Add or update in storage .env:" -ForegroundColor Cyan
            Write-Host "   PORT=6969" -ForegroundColor Cyan
        }
    }
    
    # Check gateway port (should be 8000)
    if (Test-Path $gatewayEnv) {
        $gatewayContent = Get-Content $gatewayEnv -Raw
        if ($gatewayContent -notmatch "PORT\s*=\s*8000") {
            Write-Host ""
            Write-Host "WARNING: Gateway port should be 8000!" -ForegroundColor Yellow
            Write-Host "Current configuration may use wrong port. Expected: PORT=8000" -ForegroundColor Yellow
            Write-Host "Add or update in gateway .env:" -ForegroundColor Cyan
            Write-Host "   PORT=8000" -ForegroundColor Cyan
        }
    }
    
    # Start services
    Write-Host ""
    Write-Host "=== Starting services ===" -ForegroundColor Cyan
    
    # Storage
    Write-Host ""
    Write-Host "[1/4] Starting storage service..." -ForegroundColor Green
    $storagePath = Join-Path (Join-Path $PWD "services") "storage"
    $storageCmd = "cd `"$storagePath`"; uv run src/main.py"
    Start-Process powershell -ArgumentList "-NoExit", "-Command", $storageCmd -WindowStyle Normal
    
    Start-Sleep -Seconds 2
    
    # Medgemma
    Write-Host "[2/4] Starting medgemma service..." -ForegroundColor Green
    $medgemmaPath = Join-Path (Join-Path $PWD "services") "medgemma"
    $medgemmaCmd = "cd `"$medgemmaPath`"; uv run src/main.py"
    Start-Process powershell -ArgumentList "-NoExit", "-Command", $medgemmaCmd -WindowStyle Normal
    
    Start-Sleep -Seconds 2
    
    # Gateway
    Write-Host "[3/4] Starting gateway service..." -ForegroundColor Green
    $gatewayPath = Join-Path (Join-Path $PWD "services") "gateway"
    $gatewayCmd = "cd `"$gatewayPath`"; uv run src/main.py"
    Start-Process powershell -ArgumentList "-NoExit", "-Command", $gatewayCmd -WindowStyle Normal
    
    Start-Sleep -Seconds 2
    
    # Frontend
    Write-Host "[4/4] Starting frontend..." -ForegroundColor Green
    $frontendDir = Join-Path $PWD "front"
    Push-Location $frontendDir
    if (-not (Test-Path "node_modules")) {
        Write-Host "Installing frontend dependencies..." -ForegroundColor Yellow
        bun install
        if ($LASTEXITCODE -ne 0) {
            Write-Host "ERROR: Failed to install frontend dependencies!" -ForegroundColor Red
            Pop-Location
            exit 1
        }
    }
    if (-not (Test-Path "build") -or -not (Test-Path "build/index.js")) {
        Write-Host "Building frontend..." -ForegroundColor Yellow
        Write-Host "This may take a moment..." -ForegroundColor Yellow
        bun run build
        if ($LASTEXITCODE -ne 0) {
            Write-Host "ERROR: Failed to build frontend!" -ForegroundColor Red
            Pop-Location
            exit 1
        }
        # Wait a bit for build to complete
        Start-Sleep -Seconds 2
    }
    # Check if build directory was created
    if (-not (Test-Path "build")) {
        Write-Host ""
        Write-Host "WARNING: Frontend build directory 'build' was not created!" -ForegroundColor Yellow
        Write-Host "Using development mode (bun run dev) instead..." -ForegroundColor Cyan
        Write-Host "Note: Dev mode works but is slower than production build." -ForegroundColor Yellow
        # Use dev mode as fallback
        $frontendCmd = "cd `"$frontendDir`"; bun run dev"
        Start-Process powershell -ArgumentList "-NoExit", "-Command", $frontendCmd -WindowStyle Normal
        Pop-Location
        return
    }
    
    if (-not (Test-Path "build/index.js")) {
        Write-Host ""
        Write-Host "WARNING: Frontend build file 'build/index.js' not found!" -ForegroundColor Yellow
        Write-Host "Using development mode (bun run dev) instead..." -ForegroundColor Cyan
        # Use dev mode as fallback
        $frontendCmd = "cd `"$frontendDir`"; bun run dev"
        Start-Process powershell -ArgumentList "-NoExit", "-Command", $frontendCmd -WindowStyle Normal
        Pop-Location
        return
    }
    
    Write-Host "Frontend build found, starting production server..." -ForegroundColor Green
    $frontendCmd = "cd `"$frontendDir`"; bun run build/index.js"
    Start-Process powershell -ArgumentList "-NoExit", "-Command", $frontendCmd -WindowStyle Normal
    Pop-Location
    
    Write-Host ""
    Write-Host "=== All services started! ===" -ForegroundColor Green
    Write-Host "Open browser: http://localhost:3000" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "To stop, close PowerShell windows with services" -ForegroundColor Yellow
}

function Start-Docker {
    Write-Host ""
    Write-Host "=== Starting project via Docker ===" -ForegroundColor Cyan
    
    # Check Docker
    Write-Host ""
    Write-Host "Checking Docker..." -ForegroundColor Yellow
    if (-not (Test-Command "docker")) {
        Write-Host "ERROR: Docker is not installed!" -ForegroundColor Red
        Write-Host "Install Docker Desktop: https://www.docker.com/products/docker-desktop" -ForegroundColor Yellow
        exit 1
    }
    
    if (-not (Test-Command "docker-compose")) {
        Write-Host "ERROR: docker-compose is not installed!" -ForegroundColor Red
        exit 1
    }
    
    Write-Host "Docker found!" -ForegroundColor Green
    
    # Check HUGGING_FACE_TOKEN
    if (-not $env:HUGGING_FACE_TOKEN) {
        Write-Host ""
        Write-Host "WARNING: HUGGING_FACE_TOKEN environment variable is not set!" -ForegroundColor Yellow
        Write-Host "Set Hugging Face token:" -ForegroundColor Yellow
        Write-Host "  `$env:HUGGING_FACE_TOKEN = 'your_token'" -ForegroundColor Cyan
        Write-Host "Or get token here: https://huggingface.co/settings/tokens" -ForegroundColor Yellow
        Write-Host ""
        $continue = Read-Host "Continue without token? (y/n)"
        if ($continue -ne "y") {
            exit 1
        }
    }
    
    # Start Docker Compose
    Write-Host ""
    Write-Host "Starting Docker Compose..." -ForegroundColor Green
    docker-compose up --build
}

# Main logic
if ($Help) {
    Show-Help
    exit 0
}

# Determine startup mode
if ($Native) {
    Start-Native
} elseif ($Docker -or (-not $Native)) {
    Start-Docker
}
