# dailyintegral-archive

On mac, create a LaunchAgent plist file in ~/Library/LaunchAgents, and set RunAtLoad and KeepAlive.
To load, 
``` 
launchctl load ~/Library/LaunchAgents/com.[].dailyintegral.plist
```
and to unload,
```
launchctl unload ~/Library/LaunchAgents/com.[].dailyintegral.plist
```
