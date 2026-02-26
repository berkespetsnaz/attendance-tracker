# PowerShell script to create a desktop shortcut for Attendance Tracker

$DesktopPath = [Environment]::GetFolderPath("Desktop")
$ExePath = "C:\py\attendance\dist\AttendanceTracker.exe"
$ShortcutPath = "$DesktopPath\Attendance Tracker.lnk"
$WorkingDirectory = "C:\py\attendance\dist"

# Create the shortcut
$WScriptShell = New-Object -ComObject WScript.Shell
$Shortcut = $WScriptShell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = $ExePath
$Shortcut.WorkingDirectory = $WorkingDirectory
$Shortcut.Description = "Course Attendance Tracker"
$Shortcut.Save()

Write-Host "Desktop shortcut created successfully!" -ForegroundColor Green
Write-Host "Location: $ShortcutPath" -ForegroundColor Cyan
Write-Host ""
Write-Host "You can now double-click 'Attendance Tracker' on your desktop to launch the app!" -ForegroundColor Yellow
