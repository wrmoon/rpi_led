from bottle import route, run, template, Bottle, abort
from gpiozero import LED, PWMLED
import markdown
from time import sleep

app = Bottle()
led = PWMLED(17)

@app.route('/')
def index():
    help_md = """
# LED CONTROLLER
* [`/`](/)  : This help
* [`/on`](/on) :  turn LED on
* [`/off`](/off) :  turn LED off
* [`/blink`](/blink) : blink LED 1s/1s.
* [`/blink/<on>/<off>`](/blink/0.1/0.9) : blink LED with specified on and off times in seconds.
* [`/blink/<on>/<off>/<fade_in>/<fade_out>`](/blink/1/2/1/1) : blink LED with on/off/fade times in seconds.
* [`/pulse`](/pulse) : pulse LED 1s/1s.
* [`/pulse/<fade_in>/<fade_out>`](/pulse/3/1) : pulse LED with fade times in seconds.


"""
    return markdown.markdown(help_md)

@app.route('/on')
def on():
    led.on()
    return "turning it on\r\n"

@app.route('/off')
def off():
    led.off()
    return "turning it off\r\n"

@app.route('/blink')
def blink_no_params():
    return blink()

@app.route('/blink/<on:float>/<off:float>')
def blink(on=1, off=1):
    return led.blink(on, off)

@app.route('/blink/<on:float>/<off:float>/<fade_in:float>/<fade_out:float>')
def blink(on=1, off=1, fade_in=0, fade_out=0):
    led.blink(on, off, fade_in, fade_out)
    return f"making it blink {on=}, {off=}, {fade_in=}, {fade_out=}\r\n"

@app.route('/pulse')
def pulse_no_params():
    return pulse()

@app.route('/pulse/<fade_in:float>/<fade_out:float>')
def pulse(fade_in=1, fade_out=1):
    led.pulse(fade_in, fade_out)
    return f"making it pulse {fade_in=}, {fade_out=}\r\n"


def startup():
    for r in range(3):
        led.on()
        sleep(.1)
        led.off()
        sleep(.2)

if __name__ == '__main__':
    startup()
    app.run(host='0.0.0.0', port=80)
