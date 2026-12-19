@echo off
cd /d "%~dp0"
set PRODUCER_ENABLE_CHUNKED_ENCODE=true
set FFMPEG_ENCODE_TIMEOUT_MS=3600000
set PRODUCER_PLAYER_READY_TIMEOUT_MS=240000
call npx hyperframes render --quality high --fps 30 --workers 6 --browser-timeout 180 --output renders/agent-3-niveaux-brut.mp4 > renders\render-log.txt 2>&1
echo FIN %ERRORLEVEL% >> renders\render-log.txt
