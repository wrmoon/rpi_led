# General
* Setting up the ethernet gadget was a collosal PITA. See the folder "ethernet_gadget" for the scripts I used. 
* Use `raspi-config` to get wifi working. Easiest to keep the networking stable between host and the rpi, and just
* enable wifi so the pi can talk to the internet when needed.
* when you get networking working, use the web interface to `sudo apt update` and `sudo apt upgrade`. It'll prompt you
  about using initramfs. I chose the maintainer's version.


# Web interface
* I used "bottle"

## installing bottle
No need to install pip
sudo apt install python3-bottle
Give python permission to bind to low ports:
```
bill@weblight2:~ $ readlink -f $(which python3)
/usr/bin/python3.11
bill@weblight2:~ $ sudo setcap 'cap_net_bind_service=+ep' /usr/bin/python3.11
```

