[app]
title = Calculator
package.name = calculator
package.domain = com.zalyps
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
version = 1.0
requirements = python3,kivy,requests,pyjnius,android,urllib3,certifi,charset-normalizer,idna
orientation = portrait
fullscreen = 0
android.api = 34
android.minapi = 24
android.ndk = 25b
android.accept_sdk_license = True
android.permissions = INTERNET,FOREGROUND_SERVICE,WAKE_LOCK,POST_NOTIFICATIONS
android.allow_backup = True
android.architecture = arm64-v8a,armeabi-v7a
android.wakelock = True
android.private_storage = True
p4a.bootstrap = sdl2
android.build_tools_version = 34.0.0

[buildozer]
log_level = 2
warn_on_root = 0
