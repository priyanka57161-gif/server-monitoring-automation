# Windows Server Health Check Automation

Write-Host "=================================="
Write-Host "      WINDOWS SERVER HEALTH"
Write-Host "=================================="

Write-Host "`nComputer Name:"
$env:COMPUTERNAME

Write-Host "`nCurrent Date and Time:"
Get-Date

Write-Host "`nOperating System:"
Get-CimInstance Win32_OperatingSystem |
Select-Object Caption, Version

Write-Host "`nCPU Information:"
Get-CimInstance Win32_Processor |
Select-Object Name, LoadPercentage

Write-Host "`nMemory Information:"
Get-CimInstance Win32_OperatingSystem |
Select-Object TotalVisibleMemorySize, FreePhysicalMemory

Write-Host "`nDisk Information:"
Get-CimInstance Win32_LogicalDisk -Filter "DriveType=3" |
Select-Object DeviceID, Size, FreeSpace

Write-Host "`nWindows Health Check Completed."
