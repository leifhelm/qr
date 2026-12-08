#!/usr/bin/env sh

gimp -idf --batch-interpreter python-fu-eval -b "f = Gimp.file_load(Gimp.RunMode.NONINTERACTIVE, Gio.File.new_for_path('$1'));Gimp.file_save(Gimp.RunMode.NONINTERACTIVE, f, Gio.File.new_for_path('$2'), None); f.delete()" --quit
