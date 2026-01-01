Add-Type -AssemblyName System.Windows.Forms

$response = Invoke-WebRequest -UseBasicParsing -Uri "http://localhost:8080/trigger"
$value = $response.Content

#Automatically runs every 10 seconds
while ($true) {
    # Triggers only if the webserver provides corresponding result
    if ($value -eq "0") {    
        # This reads the input.txt directly from desktop 
        # $desktopPath = [Environment]::GetFolderPath("Desktop")
        # $filePath = Join-Path $desktopPath "input.txt"
        # $content = Get-Content -Path $filePath -Raw

        # This reads from the current directory
        $basePath = (Get-Location).Path
        $filePath = Join-Path $basePath "input.txt"
        $content = Get-Content $filePath -Raw

        Write-Host "Trigger activated"
        [System.Windows.Forms.MessageBox]::Show(
            "C2 Demo",
            $content
        )
    }
    Start-Sleep -Seconds 10
}