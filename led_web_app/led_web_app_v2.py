from bottle import route, run, template, Bottle, abort, redirect, response, HTTPResponse
from bottle_autodocs import bottle_autodocs
from gpiozero import LED, PWMLED
from time import sleep

app = Bottle()
auto_docs = bottle_autodocs.BottleAutoDocs()
app.install(auto_docs)

LEDS = { 
    "green":  PWMLED(18), # pin 12
    "red":    PWMLED(12), # pin 32
    "blue":   PWMLED(13), # pin 33
    "yellow": PWMLED(19)  # pin 35
}

description = f"Color can be one of {list(LEDS)} or 'all'."

def get_color(color):
    if color not in LEDS:
        abort(404, f"unknown color: {color}.  Must be one of {list(LEDS)}")
    return LEDS[color]

@app.route('/')
def index():
    redirect('/docs')

@app.route('/reset', summary="turn all LEDs off")
def reset():
    for l in LEDS.values():
        l.off()

@app.route('/<color>/on', summary="turn given LED on", description=description)
def on(color):
    if color == "all":
        for l in LEDS.values():
            l.on()
    else:
        get_color(color).on()

@app.route('/<color>/off', summary="turn given LED off", description=description)
def off(color):
    if color == "all":
        for l in LEDS.values():
            l.off()
    else:
        get_color(color).off()

@app.route('/<color>/blink', summary="blinks given LED 50/700ms on/off", description=description)
def blink_no_params(color):
    return blink(color, 50, 700, 0, 0)

@app.route('/<color>/blink/<on:int>/<off:int>', summary="blinks given LED with on and off times in ms", description=description)
def blink(color, on, off):
    return blink(color, on, off, 0, 0)

@app.route('/<color>/blink/<on:int>/<off:int>/<fade_in:int>/<fade_out:int>', 
    summary="blinks given LED with on, off, fade_in, and fade_out times in ms", 
    description=description)
def blink(color, on, off, fade_in, fade_out):
    if color == "all":
        for l in LEDS.values():
            l.blink(on/1000., off/1000., fade_in/1000., fade_out/1000.)
    else:
        get_color(color).blink(on/1000., off/1000., fade_in/1000., fade_out/1000.)

@app.route('/<color>/pulse', summary="pulses given LED", description=description)
def pulse_no_params(color):
    return pulse(color, 1000, 1000)

@app.route('/<color>/pulse/<fade_in:int>/<fade_out:int>',
    summary="pulses given LED with fade_in and fade_out times in ms",
    description=description)
def pulse(color, fade_in, fade_out):
    if color == "all":
        for l in LEDS.values():
            l.pulse(fade_in/1000., fade_out/1000.)
    else:
        get_color(color).pulse(fade_in/1000., fade_out/1000.)


def race(time = 0.1):
    leds = list(LEDS.values())
    rleds = list(reversed(leds))
    for l in leds:
        l.on()
        sleep(time)
    for l in leds:
        l.off()
        sleep(time)
    for l in rleds:
        l.on()
        sleep(time)
    for l in rleds:
        l.off()
        sleep(time)

def startup():
    race(.1)

if __name__ == '__main__':
    startup()
    app.run(host='0.0.0.0', port=80)
