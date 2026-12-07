[app]
title = Gestion Solde
package.name = gestionsolde
package.domain = org.gestionsolde

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,db

version = 1.0.0
requirements = python3,kivy==2.3.0,kivymd==1.2.0,pillow,sqlite3

orientation = portrait
fullscreen = 0

android.api = 34
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True
android.accept_sdk_license = True

p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
