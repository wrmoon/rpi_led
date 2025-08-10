# General
These are notes to myself. This project is not meant for public consumption, really.

* Setting up the ethernet gadget was a collosal PITA. See other readme about that.
* Use `raspi-config` to get wifi working. Easiest to keep the networking stable between host and the rpi, and just
* enable wifi so the pi can talk to the internet when needed.
* When you get networking working, use the web interface to `sudo apt update` and `sudo apt upgrade`. It'll prompt you
  about using initramfs. I chose the maintainer's version.


# Web interface
* I used "bottle"

## installing bottle
python3 -m venv /home/bill/led_web_app/venv
sudo apt install python3-bottle
Give python permission to bind to low ports:
```
bill@weblight2:~ $ readlink -f $(which python3)
/usr/bin/python3.11
bill@weblight2:~ $ sudo setcap 'cap_net_bind_service=+ep' /usr/bin/python3.11
```

