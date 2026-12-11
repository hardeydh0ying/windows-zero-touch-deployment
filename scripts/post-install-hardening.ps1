<#
.SYNOPSIS
    Post-installation baseline configuration for Windows 11 workstations.
.DESCRIPTION
    Configures high-performance power settings, disables hibernation to conserve SSD space,
    and disables consumer app auto-provisioning.
#>

Write-Host "[*] Applying post-install system baseline..." -ForegroundColor Cyan

# Disable Hibernation and Sleep timeouts on AC power
powercfg /hibernate off
powercfg /change standby-timeout-ac 0
powercfg /change monitor-timeout-ac 15

# Disable Consumer Features / Suggested Apps in Start Menu
$CloudContentPath = "HKLM:\SOFTWARE\Policies\Microsoft\Windows\CloudContent"
if (-not (Test-Path $CloudContentPath)) {
    New-Item -Path $CloudContentPath -Force | Out-Null
}
Set-ItemProperty -Path $CloudContentPath -Name "DisableWindowsConsumerFeatures" -Type DWord -Value 1

# Enable Remote Desktop (Optional - uncomment if needed for lab management)
# Set-ItemProperty -Path 'HKLM:\System\CurrentControlSet\Control\Terminal Server' -Name "fDenyTSConnections" -Value 0

Write-Host "[+] Baseline configuration complete." -ForegroundColor Green
