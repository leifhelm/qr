##
# qr-quine
#
# @file
# @version 0.1

AS ?= as
AS_FLAGS ?= --32 -Os
CC ?= gcc
CC_FLAGS ?=
LD ?= ld
LD_FLAGS ?= --static --no-dynamic-linker -n -T ../common/script.ld
OBJCOPY ?= objcopy

.PHONY: all
all: preview/light.png preview/dark.png build/print.pdf

build:
	mkdir -p build

build/qr.o: qr.S | build
	$(AS) $(AS_FLAGS) -o $@ $<

build/qr: build/qr.o
	$(LD) $(LD_FLAGS) -o $@ $<

build/qr.min: build/qr
	packer --pad-text=realleif $< $@

preview:
	mkdir -p preview

preview/light.png: build/qr.min | preview
	qrencode -8 -l L -t PNG -s 3 --foreground=000000 --background=00000000 -o $@ < $<

preview/dark.png: build/qr.min | preview
	qrencode -8 -l L -t PNG -s 3 --foreground=E6E6E6 --background=00000000 -o $@ < $<

build/qr.png: build/qr.min
	qrencode -8 -l L -v 40 -t PNG -s 1 -o $@ < $<

build/card.png: Card.xcf build/qr.png
	../../common/gimp-export.sh $< $@

build/postcard-back.png: postcard-back.xcf | build
	../../common/gimp-export.sh $< $@

build/%.svg: build/%.png
	../../common/png2svg.py $< $@

build/print.pdf: print.typ build/card.svg build/postcard-back.svg
	typst compile $< $@

.PHONY: test
test: build/qr.min build/print.pdf
	build/qr.min --png > build/test.png
	zbarimg --raw --oneshot -Sbinary -Sdisable -Sqrcode.enable build/test.png > build/test.bin
	zbarimg --raw --oneshot -Sbinary -Sdisable -Sqrcode.enable build/print.pdf > build/print.bin
	diff build/test.bin build/qr.min
	diff build/print.bin build/qr.min

.PHONY: clean
clean:
	rm -rf build
	rm -rf preview

# end
