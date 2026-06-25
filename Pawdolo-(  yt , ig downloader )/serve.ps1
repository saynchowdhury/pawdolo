<#
.SYNOPSIS
    Simple HTTP Server for Pawdolo static site
.DESCRIPTION
    Serves files from the Pawdolo project directory on localhost:3000
#>

$port = 3000
$baseDir = "F:\Pawdolo-(  yt , ig downloader )"
$url = "http://localhost:$port/"

$listener = [System.Net.HttpListener]::new()
$listener.Prefixes.Add($url)

try {
    $listener.Start()
    Write-Host "=================================================" -ForegroundColor Cyan
    Write-Host "  PAWDOLO DEV SERVER ONLINE" -ForegroundColor Green
    Write-Host "  Listening at: $url" -ForegroundColor Yellow
    Write-Host "  Press Ctrl+C to stop" -ForegroundColor Gray
    Write-Host "================================================="
    Start-Process $url
    
    while ($listener.IsListening) {
        $context = $listener.GetContext()
        $request = $context.Request
        $response = $context.Response

        $response.Headers.Add("Access-Control-Allow-Origin", "*")
        $response.Headers.Add("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        $response.Headers.Add("Access-Control-Allow-Headers", "Content-Type")

        if ($request.HttpMethod -eq 'OPTIONS') {
            $response.StatusCode = 200
            $response.Close()
            continue
        }

        $localPath = $request.Url.LocalPath.TrimStart('/')
        
        # --- API PROXY FOR LOADER.TO ---
        if ($localPath -match '^api/proxy/(.*)') {
            $apiUrl = "https://loader.to/ajax/" + $Matches[1] + $request.Url.Query
            try {
                $proxyResponse = Invoke-WebRequest -Uri $apiUrl -Method $request.HttpMethod -UseBasicParsing
                $response.ContentType = $proxyResponse.Headers["Content-Type"]
                $content = $proxyResponse.Content
                $bytes = [System.Text.Encoding]::UTF8.GetBytes($content)
                $response.ContentLength64 = $bytes.Length
                $response.OutputStream.Write($bytes, 0, $bytes.Length)
            }
            catch {
                $response.StatusCode = 500
                $errBytes = [System.Text.Encoding]::UTF8.GetBytes('{"success":false,"error":"Proxy Failed"}')
                $response.OutputStream.Write($errBytes, 0, $errBytes.Length)
            }
            $response.Close()
            continue
        }
        # --- SPOTIFY OEMBED PROXY ---
        if ($localPath -match '^api/spotify-meta') {
            $spotifyUrl = $request.Url.Query.Replace("?url=", "")
            $apiUrl = "https://open.spotify.com/oembed?url=" + $spotifyUrl
            try {
                $proxyResponse = Invoke-WebRequest -Uri $apiUrl -Method "GET" -UseBasicParsing
                $response.ContentType = "application/json"
                $content = $proxyResponse.Content
                $bytes = [System.Text.Encoding]::UTF8.GetBytes($content)
                $response.ContentLength64 = $bytes.Length
                $response.OutputStream.Write($bytes, 0, $bytes.Length)
            }
            catch {
                $response.StatusCode = 500
                $errBytes = [System.Text.Encoding]::UTF8.GetBytes('{"success":false,"error":"Spotify Proxy Failed"}')
                $response.OutputStream.Write($errBytes, 0, $errBytes.Length)
            }
            $response.Close()
            continue
        }
        # --- SPOTIFY AUTH PROXY ---
        if ($localPath -match '^api/spotify-token') {
            $apiUrl = "https://open.spotify.com/get_access_token?reason=transport&productType=web_player"
            try {
                $proxyResponse = Invoke-WebRequest -Uri $apiUrl -Method "GET" -UserAgent "Mozilla/5.0" -UseBasicParsing
                $response.ContentType = "application/json"
                $content = $proxyResponse.Content
                $bytes = [System.Text.Encoding]::UTF8.GetBytes($content)
                $response.ContentLength64 = $bytes.Length
                $response.OutputStream.Write($bytes, 0, $bytes.Length)
            }
            catch {
                $response.StatusCode = 500
                $errBytes = [System.Text.Encoding]::UTF8.GetBytes('{"success":false,"error":"Token Proxy Failed"}')
                $response.OutputStream.Write($errBytes, 0, $errBytes.Length)
            }
            $response.Close()
            continue
        }

        # --- SPOTIFY API PROXY ---
        if ($localPath -match '^api/spotify-v1/(.*)') {
            $targetUrl = "https://api.spotify.com/v1/" + $Matches[1] + $request.Url.Query
            $authHeader = $request.Headers["Authorization"]
            try {
                $proxyResponse = Invoke-WebRequest -Uri $targetUrl -Headers @{"Authorization" = $authHeader } -Method "GET" -UseBasicParsing
                $response.ContentType = "application/json"
                $content = $proxyResponse.Content
                $bytes = [System.Text.Encoding]::UTF8.GetBytes($content)
                $response.ContentLength64 = $bytes.Length
                $response.OutputStream.Write($bytes, 0, $bytes.Length)
            }
            catch {
                $response.StatusCode = 500
                $errBytes = [System.Text.Encoding]::UTF8.GetBytes('{"success":false,"error":"API V1 Proxy Failed"}')
                $response.OutputStream.Write($errBytes, 0, $errBytes.Length)
            }
            $response.Close()
            continue
        }

        # --- END API PROXY ---

        if ($localPath -eq '') { $localPath = 'index.html' }

        $filePath = Join-Path $baseDir $localPath

        if (Test-Path $filePath -PathType Leaf) {
            $ext = [System.IO.Path]::GetExtension($filePath).ToLower()
            $mimeMap = @{
                '.html' = 'text/html; charset=utf-8'
                '.css'  = 'text/css; charset=utf-8'
                '.js'   = 'application/javascript; charset=utf-8'
                '.png'  = 'image/png'
                '.jpg'  = 'image/jpeg'
                '.svg'  = 'image/svg+xml'
                '.ico'  = 'image/x-icon'
            }
            $contentType = if ($mimeMap.ContainsKey($ext)) { $mimeMap[$ext] } else { 'application/octet-stream' }
            $response.ContentType = $contentType
            $content = [System.IO.File]::ReadAllBytes($filePath)
            $response.ContentLength64 = $content.Length
            $response.OutputStream.Write($content, 0, $content.Length)
        }
        else {
            # 404 fallback to index.html for SPA
            $indexPath = Join-Path $baseDir 'index.html'
            $content = [System.IO.File]::ReadAllBytes($indexPath)
            $response.ContentType = 'text/html; charset=utf-8'
            $response.ContentLength64 = $content.Length
            $response.OutputStream.Write($content, 0, $content.Length)
        }

        $response.Close()
    }
}
finally {
    $listener.Stop()
}
