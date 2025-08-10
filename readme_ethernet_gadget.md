* don't enable g_ether in cmdline.txt
* put the file `ethernet_config.sh` in `/opt`. chmod to make it executable.
* put the file  `ethernet_gadget.service` in `/etc/systemd/system`. 

Then, 
```
sudo systemctl daemon-reload
sudo systemctl enable ethernet_gadget.service
reboot
```
