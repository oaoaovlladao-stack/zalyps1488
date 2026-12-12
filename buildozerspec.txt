[app]
title = Calculator
package.name = calculator
package.domain = com.zalyps
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy,requests,pyjnius
orientation = portrait
fullscreen = 0
android.api = 33
android.minapi = 24
android.ndk = 25b
android.permissions = INTERNET,FOREGROUND_SERVICE,WAKE_LOCK
android.allow_backup = True
presplash.filename = %(source.dir)s/presplash.png
icon.filename = %(source.dir)s/icon.png

[buildozer]
log_level = 2
warn_on_root = 1
