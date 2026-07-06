[app]
title = NovaStorm
package.name = novastorm
package.domain = org.pentest.novastorm

source.dir = .
source.include_exts = py,png,jpg,kv

version = 1.0.0

requirements = python3,kivy

orientation = portrait

# فقط permissions ضروری نگه دار (بقیه ممکنه build رو خراب کنن)
android.permissions = INTERNET,ACCESS_NETWORK_STATE

android.api = 33
android.minapi = 21

# جدید و درست
p4a.bootstrap = sdl2

android.archs = arm64-v8a

android.fullscreen = False

[buildozer]
log_level = 2