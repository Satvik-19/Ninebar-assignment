# Configuration

## configuration:networking:001

Configuration > Networking

Raspberry Pi OS provides flexible options for configuring network settings. This section summarises how to manage and customise the network configuration of your Raspberry Pi, including how to:

Change the hostname of your Raspberry Pi from the desktop and by using the interactive `raspi-config` TUI.

Manage DHCP and static IP using a manual method suitable for your use case.

Set network priority from the desktop and from the command line.

Enable or disable predictable network interface names using the interactive `raspi-config` TUI. This is an advanced option that is off by default.

Enable or disable link-local address fallback using the interactive `raspi-config` TUI. This is an advanced option that is off by default.

Configure your Raspberry Pi to use a proxy server using the interactive `raspi-config` TUI. This is an advanced option that is off by default.

## configuration:networking-change-the-hostname:001

Configuration > Networking > Change the hostname

Setting a hostname is useful for the following reasons:

When you set a hostname (for example, `my-pi`), you can access your Raspberry Pi through mDNS rather than the longer, changeable IP address. For example, instead of `ssh [email protected]`, you can use `ssh [email protected]`.

If you have multiple Raspberry Pi devices on the same network, you can ensure you’re always connecting to the right Raspberry Pi by using unique hostnames (for example, `my-pi`, `pi-hole`, and `retro-pi`).

Your hostname isn’t case sensitive and can only contain:

ASCII letters from a through to z.

Digits from 0 through to 9.

Hyphens (-).

No other symbols, punctuation, or blank spaces are permitted.

Desktop

raspi-config

Select the Raspberry Pi icon in the top-left corner of the taskbar and then go to Preferences > Control Centre.

Open the System tab in the left-side menu.

Select Change Hostname.

Enter a new hostname in the Enter new hostname field.

Select OK in the bottom-right corner of the window.

## configuration:networking-change-the-hostname:002

Configuration > Networking > Change the hostname

Select Close in the bottom-right corner of the Control Centre.

Open the Terminal and run `sudo raspi-config`.

Use the keyboard to navigate to and select `1 System Options > S4 Hostname`.

Select `<OK>` to continue. This opens a screen with your current hostname.

Delete your hostname and enter a new one.

Select `<OK>` and then `<Finish>` when you’re done.

## configuration:networking-manage-dhcp-and-static-ip:001

Configuration > Networking > Manage DHCP and static IP

In a typical home network, DHCP (Dynamic Host Configuration Protocol) is managed by your router. It automatically assigns IP addresses and other networking settings (like the gateway and DNS servers) to devices as they connect.

Using DHCP allows your Raspberry Pi to connect to a network (through Wi-Fi or Ethernet) without manually configuring an IP address and other networking settings.

By default, IP addresses are temporary and can change over time as your router reassigns them as needed. If you’re running services on your Raspberry Pi (such as a web server or SSH access), it’s recommended that the device always has the same IP address. There are two main ways to achieve this:

DHCP reservation (recommended). Sometimes called a static lease, a DHCP reservation is configured on your router. It ensures that your Raspberry Pi always receives the same IP address based on its MAC address and keeps all IP management centralised on the router. Setup steps vary depending on your router’s manufacturer and interface.

## configuration:networking-manage-dhcp-and-static-ip:002

Configuration > Networking > Manage DHCP and static IP

Static IP on the device. You can manually configure a static IP address directly on your Raspberry Pi using `nmcli`. This requires manually setting the IP address, subnet mask, gateway, and DNS. We don’t recommend doing this because misconfiguration can lead to connectivity issues. You must ensure that the chosen IP is outside the router’s DHCP pool and doesn’t conflict with other devices.

## configuration:networking-set-network-priority:001

Configuration > Networking > Set network priority

When your Raspberry Pi detects multiple known networks, it can connect to any of them by default. You can prioritise networks to control which network your Raspberry Pi prefers. If you set network priority, your Raspberry Pi tries to connect to the in-range network with the highest non-negative priority:

Networks with higher numbers have higher priority; your Raspberry Pi tries to connect to the largest positive number first.

Networks set to 0 have neutral priority, which is the default. A network set to 0 is chosen after other networks with a higher positive priority number.

Networks with a negative number are low priority; your Raspberry Pi only connects to a network with negative priority if no other known network is available.

For example, consider the following four networks:

Snake (-1)

Rabbit (0)

Dog (1)

Cat (100)

If all of the above networks are in range, your Raspberry Pi first attempts to connect to the Cat network. If this network fails, it then attempts to connect to the Dog network, then the Rabbit network. If your Raspberry P detects no other known networks, it attempts to connect to the Snake network.

Desktop

CLI

## configuration:networking-set-network-priority:002

Configuration > Networking > Set network priority

Select the wireless icon in the top-right corner of the taskbar. This icon shows the strength of the Wi-Fi signal currently connected and opens Network Manager.

Select Advanced Options > Edit Connections. This opens the Network Connections window.

Find and select the network that you want to prioritise.

Select the blue gear icon at the bottom of the window.

Open the General tab.

Ensure that Connect automatically with priority is selected.

Set the numeric priority value. This controls which network your Raspberry Pi prefers when multiple known networks are available.

Select Save in the bottom-right corner of the window, then close the Network Connections window.

Before setting the priority of a network, run the following command to view the existing priority of known networks:

$ nmcli --fields AUTOCONNECT-PRIORITY,NAME connection

This outputs something like the following:

AUTOCONNECT-PRIORITY  NAME
0                     myNetwork
0                     lo
0                     Pi Towers
0                     Example
-999                  Wired connection 1

Use `nmcli connection modify` to set priority of a network. The following example sets the priority of a network named Pi Towers (in quotation marks) to 10:

$ sudo nmcli connection modify "Pi Towers" connection.autoconnect-priority 10

## configuration:networking-enable-or-disable-predictable-network-interface-names:001

Configuration > Networking > Enable or disable predictable network interface names

You can enable or disable more specific interface names to make network device naming consistent across reboots and hardware changes. This is an advanced user option that is off by default because it replaces the traditional `eth0` and `wlan0` naming schemes on some devices. Naming behaviour can vary between Raspberry Pi models and configurations.

Open the Terminal and run `sudo raspi-config`.

Use the keyboard to navigate to and select `6 Advanced Options > A2 Network Interface Names`.

Select `Yes` or `No` in response to the question Would you like to enable predictable network interface names?

Select `<OK>` to confirm this choice and then `<Finish>` when you’re done.

Reboot your Raspberry Pi for the change to take effect.

## configuration:networking-enable-or-disable-link-local-address-fallback:001

Configuration > Networking > Enable or disable link-local address fallback

You can enable or disable link-local address fallback to assign a temporary `169.254.x.x` address. This address might be assigned even if a DHCP server is available: the system first assigns a link-local address, then replaces it when a DHCP lease is obtained. If no DHCP response is received, the link-local address remains in use.

This is an advanced user option that is off by default because it can interfere with network configuration and isn’t typically needed on most networks where DHCP is available. Only enable this option if you understand this behaviour.

Open the Terminal and run `sudo raspi-config`.

Use the keyboard to navigate to and select `6 Advanced Options > A14 Link-local Fallback`.

Select `Yes` or `No` in response to the question Would you like to enable link-local fallback?

Select `<OK>` to confirm this choice and then `<Finish>` when you’re done.

Reboot your Raspberry Pi for the change to take effect.

## configuration:networking-configure-your-raspberry-pi-to-use-a-proxy-server:001

Configuration > Networking > Configure your Raspberry Pi to use a proxy server

A proxy server acts as an intermediary between a client device and the internet. To configure your Raspberry Pi to use a proxy server, you need:

The IP address or hostname and port of your proxy server.

A username and password for your proxy server (if required).

This is an advanced configuration that you should only configure if your network requires a proxy (for example, in managed, corporate, restricted environments).

Open the Terminal and run `sudo raspi-config`.

Use the keyboard to navigate to and select `6 Advanced Options > A3 Network Proxy Settings`.

Configure environment variables for proxy usage. Choose one or more of the following options depending on your needs. Each option must be configured separately, meaning you must start from step 1 for each option you want to configure:

`P1 All` applies the same proxy settings to all network traffic.

`P2 HTTP` sends all HTTP traffic through the proxy.

`P3 HTTPS` sends all HTTPS (secure) traffic through the proxy.

`P4 FTP` sends all FTP traffic through the proxy.

`P5 Exceptions` specifies addresses that should bypass the proxy.

## configuration:networking-configure-your-raspberry-pi-to-use-a-proxy-server:002

Configuration > Networking > Configure your Raspberry Pi to use a proxy server

Select `<OK>` and then `<OK>` again.

Select `<Finish>` when you’re done.

Reboot your Raspberry Pi for the change to take effect.

For options `P1` through to `P4`, enter the proxy in the following format, replacing `<proxy_ip_address>` with the IP address of your proxy and `<proxy_port>` with the port of your proxy:

http://<proxy_ip_address>:<proxy_port>

If your proxy requires a username and password, add them using the following format, replacing `<username>` and `<password>` with the username and password you use to authenticate to your proxy.

http://<username>:<password>@<proxy_ip_address>:<proxy_port>

For option `P5`, enter a comma-separated list of addresses that can bypass the proxy. Add additional domains or IP ranges as needed.

no_proxy=“localhost,127.0.0.1”

## configuration:wireless-connection:001

Configuration > Wireless connection

This section covers how to:

Configure a Wi-Fi connection, specifically, how to:

Enable wireless networking (set WLAN country), which is a prerequisite for connecting to a wireless network, which you can do from the desktop and using the interactive `raspi-config` TUI.

Find networks to connect to, which you can do from the desktop and from the command line.

Connect to a wireless network, which you can do from the desktop and from the command line.

Enable or disable WLAN power saving, which is an advanced option set through the interactive `raspi-config` TUI.

Connect Bluetooth peripherals, such as a mouse or keyboard, which you can do from the desktop.

The Wi-Fi connection requires either a Raspberry Pi with built-in wireless connectivity or a wireless USB stick plugged into it.

## configuration:wireless-connection-enable-wireless-networking-set-wlan-country:001

Configuration > Wireless connection > Enable wireless networking (set WLAN country)

On Raspberry Pi devices equipped with dual-band wireless, networking is automatically disabled as a safety measure until a Wireless LAN (WLAN) country is set. This applies from Raspberry Pi 3B+ onwards, Compute Module 4 onwards, and all keyboard computers (Raspberry Pi 400, 500, and 500+).

Setting the WLAN country specifies where you use your Raspberry Pi. This allows your Raspberry Pi to choose the correct frequency bands for 5 GHz networking. When you’ve specified a WLAN country, you can use your Raspberry Pi device’s built-in wireless networking module. You only need to set the WLAN country once unless you want to change it.

Important | Selecting the correct Wi-Fi regulatory domain is critical because it determines available channels, transmit power, and overall network performance; incorrect settings can cause legal issues, increased interference, reduced capacity, and degraded connectivity.

Typically, WLAN country is set when you install an OS onto your boot media using Raspberry Pi Imager, but you can also set it up or change it later through the desktop GUI or from the Terminal (through the `raspi-config` TUI and using `nmcli` commands).

Desktop

## configuration:wireless-connection-enable-wireless-networking-set-wlan-country:002

Configuration > Wireless connection > Enable wireless networking (set WLAN country)

raspi-config and nmcli

Select the Raspberry Pi icon in the top-left corner of the taskbar.

Select Preferences > Control Centre.

Open the Localisation tab.

Select Set WLAN Country at the bottom of the list.

Choose your country from the Country dropdown menu.

Select OK and then Close.

Open the Terminal and run `sudo raspi-config`.

Use the keyboard to navigate to and select `5 Localisation options > L4 WLAN Country`.

Navigate through the list of countries and select the country that applies to you.

Select `<OK>`. This opens a confirmation window. Select `<OK>` again.

In a new Terminal, run the following command to check that the Wi-Fi radio module on your Raspberry Pi is enabled:

$ nmcli radio wifi

If this command returns `enabled`, you’re ready to configure your Wi-Fi connection. If the command returns `disabled`, enable Wi-Fi with the following command:

$ nmcli radio wifi on

## configuration:wireless-connection-find-networks:001

Configuration > Wireless connection > Find networks

Before connecting to a wireless network, you must find or specify an available one. On Raspberry Pi OS, you can view nearby Wi-Fi networks either using Network Manager in the desktop GUI, or through the command line.

Desktop

CLI

To view available Wi-Fi networks from the desktop, select the wireless icon in the top-right corner of the taskbar. This icon shows the strength of the Wi-Fi signal currently connected and opens Network Manager. From Raspberry Pi OS Bookworm onwards, Network Manager is the default network configuration tool.

The Network Manager shows a list of available wireless networks. The icons next to each available network indicate:

Whether the network is operating on a 5 GHz frequency band (5G icon).

Whether the network is secured (padlock icon).

The signal strength of the network (four-bar Wi-Fi icon).

If a message appears telling you no access points (AP) were found, for example, 'No APs found - scanning', wait a few seconds for Network Manager to find your network.

If your wireless network isn’t present in the menu because it has a hidden SSID, follow the instructions in Connect to a wireless network.

To view available Wi-Fi networks from the Terminal, run the following command:

## configuration:wireless-connection-find-networks:002

Configuration > Wireless connection > Find networks

$ nmcli dev wifi list

This returns an output like the following:

IN-USE  BSSID              SSID            MODE   CHAN  RATE        SIGNAL  BARS  SECURITY
        90:72:40:1B:42:05  myNetwork       Infra  132   405 Mbit/s  89      ****  WPA2
        90:72:42:1B:78:04  myNetwork5G     Infra  11    195 Mbit/s  79      ***   WPA2
        9C:AB:F8:88:EB:0D  Pi Towers       Infra  1     260 Mbit/s  75      ***   WPA2 802.1X
        B4:2A:0E:64:BD:BE  Example         Infra  6     195 Mbit/s  37      **    WPA1 WPA2

Search for the name of the network you’d like to connect to in the SSID column of the output. Use the SSID and password to connect to the network, as described in Connect to a wireless network.

## configuration:wireless-connection-connect-to-a-wireless-network:001

Configuration > Wireless connection > Connect to a wireless network

You can set up wireless connection from the desktop and using `nmcli` (NetworkManager Command Line Interface) commands.

`nmcli` is a command-line method of configuring a system’s network settings. The command line instructions outlined below use only a few `nmcli` commands. However, `nmcli` offers numerous commands that you might find useful for managing wireless connections. For more information, see the nmcli network manager documentation.

Note | The following instructions work for WEP, WPA, WPA2, and WPA3 networks, but might not work for enterprise networks.

Desktop

Desktop (hidden network)

CLI

To change or add a wireless network from the desktop GUI, open the Network Manager, as described in Find networks and, if the wireless network you want to connect to isn’t hidden:

Select the appropriate wireless network. If your wireless network isn’t listed because it’s a hidden network, follow the instructions for a hidden network instead.

If you don’t already have a wireless network selected, or if you have previously turned it off, select Turn On Wireless LAN. Then, select a wireless network from the menu.

If you’re already connected to a wireless network, choose a different one from the menu.

## configuration:wireless-connection-connect-to-a-wireless-network:002

Configuration > Wireless connection > Connect to a wireless network

If prompted to, enter the password for that wireless network.

Select Connect in the bottom-right corner of the window.

If your wireless network isn’t present in the Network Manager menu because it has a hidden SSID:

Open the Network Manager, as described in Find networks, and select Advanced Options > Connect to Hidden Wireless Network.

Enter the network’s name.

Choose the network’s security from the dropdown menu. This adds fields to the window that differ depending on your choice, for example, username and password.

Select Connect in the bottom-right corner of the window.

To change or add a wireless network from the command line, you first need the name of the network SSID, which you can find by following the instructions in Find networks from the command line.

When you have the SSID, run the following command, replacing `<example_ssid>` with the name of the network you’re trying to connect to:

$ sudo nmcli --ask dev wifi connect <example_ssid>

Enter the network password when prompted. Your Raspberry Pi then automatically connects to the network.

## configuration:wireless-connection-connect-to-a-wireless-network:003

Configuration > Wireless connection > Connect to a wireless network

If an error output appears telling you that Secrets were required, but not provided, you entered an incorrect password. Run the above command again and re-enter your password correctly.

If the network you’re connecting to doesn’t use a password, run the following command instead, replacing `<example_ssid>` with the name of the network you’re trying to connect to:

$ sudo nmcli dev wifi connect <example_ssid>

Warning | Unsecured wireless networks can put your personal information at risk. Whenever possible, use a secured wireless network or VPN.

If you’re connecting to a hidden network, run the following command instead, replacing `<example_ssid>` with the name of the network you’re trying to connect to:

$ sudo nmcli --ask dev wifi connect <example_ssid> hidden yes

To check that you’re connected to a network, run the following command:

$ nmcli dev wifi list

An asterisk (*) in the `IN-USE` column on the same row as the SSID for the network you’re connected to confirms that your Raspberry Pi is successfully connected.

## configuration:wireless-connection-connect-to-a-wireless-network:004

Configuration > Wireless connection > Connect to a wireless network

Note | If you’re an advanced user, you can also manually edit your connection configuration by editing the Network Manager connection files in the `/etc/NetworkManager/system-connections` directory. From here, you can edit things like SSID (network name), password, security type (for example WPA2), IP addresses, and DNS settings.

## configuration:wireless-connection-enable-or-disable-wlan-power-saving:001

Configuration > Wireless connection > Enable or disable WLAN power saving

WLAN power saving is an advanced option in `raspi-config` that we don’t recommend setting unless instructed to by a Raspberry Pi engineer. Disabling power saving is applied immediately and persists for future connections. Enable this setting with caution; it might improve connection stability but increase power consumption.

Open the Terminal and run `sudo raspi-config`.

Use the keyboard to navigate to and select `6 Advanced Options > A13 WLAN Power Save`.

Select `Yes` or `No` in response to the question Would you like to enable WLAN power saving?

Select `<OK>` to confirm this choice and then `<Finish>` when you’re done.

## configuration:wireless-connection-connect-bluetooth-peripherals:001

Configuration > Wireless connection > Connect Bluetooth peripherals

If your Bluetooth device doesn’t include a USB dongle, you can connect it from the desktop GUI. To discover and pair a Bluetooth keyboard or mouse:

From the top menu, select the Bluetooth icon directly to the left of the Wi-Fi icon.

Select Add Device. This opens the Add New Device window.

Wait for the device to appear in the window and then select it.

Select Pair in the bottom-right corner of the window.

Select OK to confirm that you’d like to pair with the device.

## configuration:hardware-communication:001

Configuration > Hardware communication

This section covers how to enable hardware communication protocols on your Raspberry Pi so that your Raspberry Pi can interact with external devices, such as sensors, displays, and microcontrollers. Specifically, this section covers how to:

Enable or disable SPI for high-speed communication with peripherals, such as small displays. You can do this from the desktop and using the interactive `raspi-config` TUI.

Enable or disable I2C for communication with low-speed devices like sensors, RTC modules, and some HATs. You can do this from the desktop and using the interactive `raspi-config` TUI.

Enable or disable the one-wire interface for simple communication with devices like temperature sensors and LEDs. You can do this from the desktop and using the interactive `raspi-config` TUI.

Enable or disable serial port for UART communication with other devices. You can do this from the desktop and using the interactive `raspi-config` TUI.

Configure UARTs for different purposes, such as selecting which UART is used for communication and adjusting serial settings. Most of these instructions involve using the command line.

## configuration:hardware-communication-enable-or-disable-spi:001

Configuration > Hardware communication > Enable or disable SPI

Enabling SPI (Serial Peripheral Interface) allows your Raspberry Pi to communicate with compatible devices using a high-speed synchronous protocol. Specifically, enabling SPI does two things:

Turns on the SPI interface on your Raspberry Pi.

Loads the SPI kernel module at boot so that connected devices can communicate.

You can enable SPI from the desktop and using the interactive `raspi-config` TUI.

Desktop

raspi-config

Select the Raspberry Pi icon in the top-left corner of the taskbar and then go to Preferences > Control Centre.

Open the Interfaces tab in the left-side menu.

Use the toggle next to SPI to turn it on or off.

Select Close in the bottom-right corner of the Control Centre.

Open the Terminal and run `sudo raspi-config`.

Use the keyboard to navigate to and select `3 Interface Options > I4 SPI`.

Select `Yes` or `No` in response to the question Would you like the SPI interface to be enabled?

Select `<OK>` and then `<Finish>` when you’re done.

## configuration:hardware-communication-enable-or-disable-i2c:001

Configuration > Hardware communication > Enable or disable I2C

Enabling I2C (Inter-Integrated Circuit) allows your Raspberry Pi to communicate with low-speed peripherals, such as sensors and real-time clocks. Specifically, enabling I2C does two things:

Turns on the I2C interface on your Raspberry Pi.

Loads the I2C kernel module at boot so that connected devices can communicate.

You can enable I2C from the desktop and using the interactive `raspi-config` TUI.

Desktop

raspi-config

Select the Raspberry Pi icon in the top-left corner of the taskbar and then go to Preferences > Control Centre.

Open the Interfaces tab in the left-side menu.

Use the toggle next to I2C to turn it on or off.

Select Close in the bottom-right corner of the Control Centre.

Open the Terminal and run `sudo raspi-config`.

Use the keyboard to navigate to and select `3 Interface Options > I5 I2C`.

Select `Yes` or `No` in response to the question Would you like the ARM I2C interface to be enabled?

Select `<OK>` and then `<Finish>` when you’re done.

## configuration:hardware-communication-enable-or-disable-the-one-wire-interface:001

Configuration > Hardware communication > Enable or disable the one-wire interface

Enabling the one-wire interface allows your Raspberry Pi to communicate with simple devices, such as temperature sensors. You can enable and disable the one-wire interface from the desktop and using the interactive `raspi-config` TUI.

Desktop

raspi-config

Select the Raspberry Pi icon in the top-left corner of the taskbar and then go to Preferences > Control Centre.

Open the Interfaces tab in the left-side menu.

Use the toggle next to 1-Wire to turn it on or off.

Select Close in the bottom-right corner of the Control Centre.

Reboot your Raspberry Pi for changes to take effect.

Open the Terminal and run `sudo raspi-config`.

Use the keyboard to navigate to and select `3 Interface Options > I7 1-Wire`.

Select `Yes` or `No` in response to the question Would you like the one-wire interface to be enabled?

Select `<OK>` and then `<Finish>` when you’re done.

Reboot your Raspberry Pi for changes to take effect.

## configuration:hardware-communication-enable-or-disable-serial-port:001

Configuration > Hardware communication > Enable or disable serial port

Enabling the Serial Port allows your Raspberry Pi to communicate over UART (Universal Asynchronous Receiver-Transmitter) with other devices, such as microcontrollers. There are two separate serial settings, which control different things:

Serial port hardware. Enables the UART pins (TX/RX) for communication.

Serial console. Sends kernel boot messages and provides a login shell over the serial connection.

You can enable and disable these serial port options separately from the desktop and using the interactive `raspi-config` TUI. For most hardware projects, you enable the serial port hardware and disable the serial console.

Desktop

raspi-config

Select the Raspberry Pi icon in the top-left corner of the taskbar and then go to Preferences > Control Centre.

Open the Interfaces tab in the left-side menu.

Use the toggles to turn on the following settings as needed:

Serial Port, which enables and disables UART hardware.

Serial Console, which enables and disables login shell over serial.

Select Close in the bottom-right corner of the Control Centre.

Reboot your Raspberry Pi for changes to take effect.

Open the Terminal and run `sudo raspi-config`.

## configuration:hardware-communication-enable-or-disable-serial-port:002

Configuration > Hardware communication > Enable or disable serial port

Use the keyboard to navigate to and select `3 Interface Options > I6 Serial Port`.

Select `Yes` or `No` in response to the question Would you like a login shell to be accessible over serial? This controls the serial console.

If you selected no to the first question, you are now asked to select `Yes` or `No` in response to the question Would you like the serial port hardware to be enabled? This controls the UART hardware.

Select `<OK>` and then `<Finish>` when you’re done.

Reboot your Raspberry Pi for changes to take effect.

## configuration:hardware-communication-configure-uarts:001

Configuration > Hardware communication > Configure UARTs

UART (Universal Asynchronous Receiver-Transmitter) is a hardware communication protocol used for serial communication. UARTs on Raspberry Pi devices allow you to communicate with peripheral devices and to access the Linux terminal through a serial console.

## configuration:hardware-communication-configure-uarts-prerequisite-information:001

Configuration > Hardware communication > Configure UARTs > Prerequisite information

To use UARTs on a Raspberry Pi, you must ensure that the correct UART is enabled, assigned to the appropriate pins, and not conflicting with other system services such as the serial console or Bluetooth.

## configuration:hardware-communication-configure-uarts-prerequisite-information-uart-types:001

Configuration > Hardware communication > Configure UARTs > Prerequisite information > UART types

Raspberry Pi supports two types of UART:

PL011. A full-featured, 16550-compatible UART that provides hardware-timed serial communication.

Mini UART. A lightweight UART that provides a simple and efficient serial interface.

Unlike PL011, the mini UART has no break detection, no framing errors detection, no parity bit, and no receive timeout interrupt. The mini UART also has smaller FIFOs. Combined with the lack of flow control, this makes the mini UART more prone to losing characters at higher baud rates. It’s also generally less capable than PL011, mainly due to its baud rate link to the VPU clock speed. Further information about the mini UART can be found in the SoC peripherals document.

Neither the mini UART nor the BCM2835 implementation of PL011 has DCD, DSR, DTR, or RI signals.

Warning | All UARTs operate at 3.3 V; connecting to 5 V systems causes damage. For 5 V systems, use a level-shifter or a USB-to-3.3 V serial adaptor.

## configuration:hardware-communication-configure-uarts-prerequisite-information-uart-types:002

Configuration > Hardware communication > Configure UARTs > Prerequisite information > UART types

The available UART interfaces vary by Raspberry Pi model. The following table summarises the default UART configurations across common Raspberry Pi devices.

Model | UARTs
Raspberry Pi Zero, 1, 2, and 3; Compute Module 1, 3, and 3+ | `UART0`: PL011 `UART1`: mini UART

Model | UARTs
Raspberry Pi 4, 400, and Compute Module 4 and 4S | `UART0`: PL011 `UART1`: mini UART `UART2` through to `UART5`: PL011 (disabled by default)

Model | UARTs
Raspberry Pi 5, 500, 500+, and Compute Module 5 | `UART0` through to `UART4` and `UART10` (also called the debug UART): PL011 (disabled by default) No mini UART

On Compute Modules, all UARTs are disabled by default and can be enabled through a Device Tree overlay, for example:

$ dtoverlay=uart1,txd1_pin=32,rxd1_pin=33

## configuration:hardware-communication-configure-uarts-prerequisite-information-primary-and-secondary-uarts:001

Configuration > Hardware communication > Configure UARTs > Prerequisite information > Primary and secondary UARTs

The primary UART is the main serial interface that a Raspberry Pi exposes. This is the UART that you typically use when you connect external devices and for a Linux serial console.

For all Raspberry Pi devices other than Raspberry Pi 5, the primary UART is routed to specific GPIO pins:

GPIO 14 (transmit) is pin 8 on the GPIO header.

GPIO 15 (receive) is pin 10 on the GPIO header.

On Raspberry Pi 5, by default the primary UART is exposed through the dedicated debug header instead (`UART10`). This dedicated debug header is a three-pin header labelled `UART`. However, the following `config.txt` settings can change the primary UART:

If `enable_rp1_uart` is set to 1, Raspberry Pi 5 routes later firmware debug messages, including all file accesses, through the UART on GPIO 14 and 15.

## configuration:hardware-communication-configure-uarts-prerequisite-information-primary-and-secondary-uarts:002

Configuration > Hardware communication > Configure UARTs > Prerequisite information > Primary and secondary UARTs

If there is no UART cable plugged into the dedicated debug header and `enable_uart` is set to 1, Raspberry Pi 5 automatically routes kernel logging debug output to the UART on GPIO 14 and 15.

The secondary UART is another serial interface available internally on the system; it isn’t typically exposed through the GPIO header pins by default. On models with built-in wireless, this UART is commonly connected internally to the Bluetooth controller. This allows the system to communicate with Bluetooth hardware without using the external GPIO pins.

Model | Primary (Linux console) | Secondary (Bluetooth on Raspberry Pi devices with wireless)
Raspberry Pi Zero | `UART0` | `UART1`

Model | Primary (Linux console) | Secondary (Bluetooth on Raspberry Pi devices with wireless)
Raspberry Pi Zero W and Zero 2 W | `UART1` | `UART0`

Model | Primary (Linux console) | Secondary (Bluetooth on Raspberry Pi devices with wireless)
Raspberry Pi 1 and 2 | `UART0` | `UART1`

## configuration:hardware-communication-configure-uarts-prerequisite-information-primary-and-secondary-uarts:003

Configuration > Hardware communication > Configure UARTs > Prerequisite information > Primary and secondary UARTs

Model | Primary (Linux console) | Secondary (Bluetooth on Raspberry Pi devices with wireless)
Raspberry Pi 3 and 4 | `UART1` | `UART0`

Model | Primary (Linux console) | Secondary (Bluetooth on Raspberry Pi devices with wireless)
Raspberry Pi 5 | `UART10` | Dedicated UART

Model | Primary (Linux console) | Secondary (Bluetooth on Raspberry Pi devices with wireless)
Compute Module 1, 3, 3+, and 4 | `UART0` | `UART1`

## configuration:hardware-communication-configure-uarts-prerequisite-information-linux-device-names:001

Configuration > Hardware communication > Configure UARTs > Prerequisite information > Linux device names

In Linux, UARTs are accessed through files in `/dev/`. Each UART appears as a device node. These nodes act as interfaces that allow software to send and receive data by reading from or writing to the file.

Device node | Type | Description
`/dev/ttyS0` | Hardware | Mini UART

Device node | Type | Description
`/dev/ttyAMA0` | Hardware | First PL011 (`UART0`)

Device node | Type | Description
`/dev/ttyAMA10` | Hardware | Debug UART on Raspberry Pi 5

Device node | Type | Description
`/dev/serial0` | Symbolic link | Primary UART: Depending on model, points to `/dev/ttyS0`, `/dev/ttyAMA0`, or `/dev/ttyAMA10` (Raspberry Pi 5).

Device node | Type | Description
'/dev/serial1' | Symbolic link | Secondary UART: Points to `/dev/ttyAMA0` or `/dev/ttyS0`.

## configuration:hardware-communication-configure-uarts-prerequisite-information-linux-device-names:002

Configuration > Hardware communication > Configure UARTs > Prerequisite information > Linux device names

Because different Raspberry Pi models use different hardware for their primary serial port, Raspberry Pi OS creates symbolic links that point to the correct hardware port.

For Bookworm and later, `/dev/serial1` might not exist by default. To enable it, add the following to `config.txt`:

$ dtparam=krnbt=off

This option might not work on all models in the future. Only use this option if there’s no other alternative for your use case.

## configuration:hardware-communication-configure-uarts-prerequisite-information-mini-uart-and-core-frequency:001

Configuration > Hardware communication > Configure UARTs > Prerequisite information > Mini UART and core frequency

Because the mini UART clock is derived from the VPU core clock, its reliability is affected when the core frequency changes dynamically; when the core clock frequency changes, the UART baud rate also changes. Variable core frequency disables the mini UART if it is primary or when Bluetooth is off. To enable it, set a fixed VPU clock:

$ enable_uart=1

The following table summarises the different configuration options and what happens in each case when you combine whether the mini UART is primary or secondary and whether the core clock is fixed or variable.

Mini UART set to | Core clock | Result
Primary UART | Variable | Mini UART disabled

Mini UART set to | Core clock | Result
Primary UART | Fixed (`enable_uart=1`) | Mini UART enabled; core fixed at 250 MHz (or turbo frequency if forced)

Mini UART set to | Core clock | Result
Secondary UART | Variable | Mini UART disabled

Mini UART set to | Core clock | Result
Secondary UART | Fixed (`core_freq=250`) | Mini UART enabled

## configuration:hardware-communication-configure-uarts-prerequisite-information-mini-uart-and-core-frequency:002

Configuration > Hardware communication > Configure UARTs > Prerequisite information > Mini UART and core frequency

The system automatically determines whether to enable UART based on which hardware type is assigned as the primary UART. If the primary interface is PL011, the system defaults to 'on'. If the primary interface is the more sensitive mini UART, the system defaults to 'off' unless explicitly overridden to avoid issues with dynamic frequency scaling.

Primary UART | Default enable_uart
Mini UART | 0

Primary UART | Default enable_uart
PL011 (`UART0` or `UART10`) | 1

## configuration:hardware-communication-configure-uarts-change-the-primary-uart:001

Configuration > Hardware communication > Configure UARTs > Change the primary UART

The primary UART is the serial interface assigned to the Linux console and exposed as the `/dev/serial0` device node. The default primary UART differs between models. For more information, see Primary and secondary UARTs.

You might want to change the primary UART, for example, to move the serial console onto the 40-pin GPIO header or to free a UART for your own use. How you change it depends on which Raspberry Pi device you have:

Raspberry Pi Zero W, Zero 2 W, 3, and 4. On these models, the more capable PL011 `UART0` is connected to the Bluetooth controller by default, so the mini UART is the primary UART on GPIO 14 and 15. To make `UART0` the primary UART instead, you can do one of the following things:

Disable Bluetooth. For more information, see Disable Bluetooth and make UART0 primary.

Move Bluetooth to the mini UART to keep it enabled. For more information, see Switch Bluetooth to use mini UART and make UART0 primary.

## configuration:hardware-communication-configure-uarts-change-the-primary-uart:002

Configuration > Hardware communication > Configure UARTs > Change the primary UART

Raspberry Pi 5, 500, 500+, and Compute Module 5. The primary UART is the dedicated debug header (`UART10`) by default, so the serial console doesn’t appear on the 40-pin GPIO header out of the box. To route console output to `UART0` on GPIO 14 and 15 instead, add the following to `config.txt`:

enable_uart=1

When no cable is connected to the dedicated debug header, this routes the console to GPIO 14 and 15.

For information about this setting’s firmware behaviour, see Primary and secondary UARTs.

All other models. `UART0` is already the primary UART on GPIO 14 and 15, so no change is required.

After changing the primary UART, enable or disable the serial console to suit your use case, as described in Enable or disable serial port. Reboot your Raspberry Pi for the changes to take effect.

## configuration:hardware-communication-configure-uarts-change-the-primary-uart:003

Configuration > Hardware communication > Configure UARTs > Change the primary UART

Note | If you’ve recently switched to a Raspberry Pi 5 and your serial console no longer appears on the 40-pin GPIO header, this is expected: the primary UART is now the dedicated debug header. Add `enable_uart=1` to `config.txt`, as described in this section, to route the console back to GPIO 14 and 15.

## configuration:hardware-communication-configure-uarts-disable-the-linux-serial-console:001

Configuration > Hardware communication > Configure UARTs > Disable the Linux serial console

By default, the primary UART is assigned to the Linux console. If you want to use the primary UART for connecting to other serial devices, you must disable the console while leaving the UART enabled. You can do this from the desktop and using the interactive `raspi-config` TUI:

Desktop

raspi-config

Select the Raspberry Pi icon in the top-left corner of the taskbar and then go to Preferences > Control Centre.

Open the Interfaces tab in the left-side menu.

Turn on serial port hardware using the toggle next to Serial Port.

Turn off serial console using the toggle next to Serial Console.

Select Close in the bottom-right corner of the Control Centre.

Reboot your Raspberry Pi for changes to take effect.

Open the Terminal and run `sudo raspi-config`.

Use the keyboard to navigate to and select `3 Interface Options > I6 Serial Port`.

Select `No` in response to the question Would you like a login shell to be accessible over serial? This disables the serial console.

Select `Yes` in response to the question Would you like the serial port hardware to be enabled? This enables the serial port hardware.

## configuration:hardware-communication-configure-uarts-disable-the-linux-serial-console:002

Configuration > Hardware communication > Configure UARTs > Disable the Linux serial console

Select `<OK>` and then `<Finish>` when you’re done.

Reboot your Raspberry Pi for changes to take effect.

## configuration:hardware-communication-configure-uarts-enable-early-console-for-linux:001

Configuration > Hardware communication > Configure UARTs > Enable early console for Linux

For kernel debugging or monitoring early boot stages, the Linux console might not be immediately available. Enabling early console support for one of the UARTs can help to diagnose boot problems and hardware initialisation issues.

To enable early console support, add the relevant `earlycon` parameter to `cmdline.txt`, depending on your Raspberry Pi model and UART.

Note | `earlycon=uart8250` outputs over the mini UART. `earlycon=pl011` outputs over the full PL011 UART.

Model | Parameter string (add to `cmdline.txt`)
Raspberry Pi 5 (through the debug header) | `earlycon=pl011,0x107d001000,115200n8`

Model | Parameter string (add to `cmdline.txt`)
Raspberry Pi 4, 400, Compute Module 4, and 4S | `earlycon=uart8250,mmio32,0xfe215040 earlycon=pl011,mmio32,0xfe201000`

## configuration:hardware-communication-configure-uarts-enable-early-console-for-linux:002

Configuration > Hardware communication > Configure UARTs > Enable early console for Linux

Model | Parameter string (add to `cmdline.txt`)
Raspberry Pi 2, 3, 3+, Zero 2 W, Compute Module 3, and 3+ | `earlycon=uart8250,mmio32,0x3f215040 earlycon=pl011,mmio32,0x3f201000`

Model | Parameter string (add to `cmdline.txt`)
Raspberry Pi 1, Zero, Zero W, and Compute Module 1 | `earlycon=uart8250,mmio32,0x20215040 earlycon=pl011,mmio32,0x20201000`

The baud rate defaults to 115200 bps.

Warning | Selecting the wrong early console can prevent your Raspberry Pi from booting

## configuration:hardware-communication-configure-uarts-configure-device-tree-overlays-for-uarts:001

Configuration > Hardware communication > Configure UARTs > Configure Device Tree Overlays for UARTs

You can use Device Tree Overlays to configure UART functionality, such as enabling additional UARTs, switching Bluetooth between PL011 and mini UART, or remapping GPIO pins used by UARTs.

When specifying an overlay in `config.txt`, use the overlay name only. The `-overlay.dts` suffix from the source filename is omitted.

You can find various UART Device Tree overlay definitions in the kernel GitHub. The two most useful overlays are:

`disable-bt`

`miniuart-bt`

## configuration:hardware-communication-configure-uarts-configure-device-tree-overlays-for-uarts-disable-bluetooth-and-make-uart0-primary:001

Configuration > Hardware communication > Configure UARTs > Configure Device Tree Overlays for UARTs > Disable Bluetooth and make UART0 primary

To disable the Bluetooth modem initialisation service and make the first PL011 (UART0) the primary UART:

Disable the Bluetooth modem service:

$ sudo systemctl disable hciuart

Open the configuration file:

$ sudo nano /boot/firmware/config.txt

Add the overlay to the configuration file:

dtoverlay=disable-bt

Save the file (Ctrl+O) and exit (Ctrl+X).

Reboot your Raspberry Pi for the changes to take effect.

## configuration:hardware-communication-configure-uarts-configure-device-tree-overlays-for-uarts-switch-bluetooth-to-use-mini-uart-and-make-uart0-primary:001

Configuration > Hardware communication > Configure UARTs > Configure Device Tree Overlays for UARTs > Switch Bluetooth to use mini UART and make UART0 primary

To keep Bluetooth enabled but reassign it to the mini UART while making the first PL011 (UART0) the primary UART:

Open the configuration file:

$ sudo nano /boot/firmware/config.txt

Set a fixed VPU core clock in the configuration file by adding either:

`force_turbo=1` (locks clock to maximum)

`core_freq=250` (locks clock to standard speed)

Add the overlay to the configuration file:

dtoverlay=miniuart-bt

Save the file (Ctrl+O) and exit (Ctrl+X).

Reboot your Raspberry Pi for the changes to take effect

This can reduce the maximum usable baud rate for Bluetooth.

## configuration:hardware-communication-configure-uarts-configure-device-tree-overlays-for-uarts-enable-additional-uarts-on-raspberry-pi-4-400-cm4-and-cm4s:001

Configuration > Hardware communication > Configure UARTs > Configure Device Tree Overlays for UARTs > Enable additional UARTs on Raspberry Pi 4, 400, CM4, and CM4S

The overlays `uart2`, `uart3`, `uart4`, and `uart5` are used to enable the four additional UARTs on Raspberry Pi 4, 400, Compute Module 4, and Compute Module 4S.

For Raspberry Pi 5, 500, 500+ and Compute Module 5, `uart0-pi5`, `uart1-pi5`, `uart2-pi5`, `uart3-pi5` and `uart4-pi5` overlays are used.

To see the available pins and options for these UARTs, use the following help command, replacing `x` in `uartx` with the UART number you want to investigate:

dtoverlay -h uartx

Alternatively, refer to `/boot/firmware/overlays/README` for details on Device Tree Overlays.

Then, to apply an overlay, add it to `config.txt`:

Open the configuration file:

## configuration:hardware-communication-configure-uarts-configure-device-tree-overlays-for-uarts-enable-additional-uarts-on-raspberry-pi-4-400-cm4-and-cm4s:002

Configuration > Hardware communication > Configure UARTs > Configure Device Tree Overlays for UARTs > Enable additional UARTs on Raspberry Pi 4, 400, CM4, and CM4S

$ sudo nano /boot/firmware/config.txt

Add the overlay to `config.txt`, replacing `x` in `uartx` with the appropriate UART number:

dtoverlay=uartx

Save the file (Ctrl+O) and exit (Ctrl+X).

Reboot your Raspberry Pi for the changes to take effect

## configuration:boot-behaviour:001

Configuration > Boot behaviour

Boot behaviour determines what your Raspberry Pi loads when it starts up. You can configure it to either launch a full desktop graphical user interface (GUI) or start in a text-based command-line interface (CLI), also referred to as console mode. For instructions, see Boot to console or desktop.

You can also control what is displayed during boot. Specifically, you can turn the standard Plymouth splash screen on or off, and you can replace the default early boot Raspberry Pi splash screen with a custom early boot splash screen. For instructions, see Configure splash screens.

This section also covers the kernel command line, which is the primary mechanism for passing low-level instructions to the Linux kernel during the boot process. While the bootloader initialises the hardware (through `config.txt`), the kernel command line defines how the OS itself behaves when it takes over (through `cmdline.txt`). For instructions, see Configure the kernel command line.

Note | If you’re looking for information about auto login, see Require a password from startup.

## configuration:boot-behaviour-boot-to-console-or-desktop:001

Configuration > Boot behaviour > Boot to console or desktop

You can choose whether to boot your Raspberry Pi to console or to desktop when you start up your Raspberry Pi from the desktop and using the interactive `raspi-config` TUI.

Desktop

raspi-config

Select the Raspberry Pi icon in the top-left corner of the taskbar and then go to Preferences > Control Centre.

Open the System tab in the left-side menu.

Next to Boot, choose either To desktop or To CLI. Selecting To CLI turns off desktop auto login, requiring you to enter your password if you change this setting back to To desktop in the future.

Select Close in the bottom-right corner of the Control Centre.

Reboot your Raspberry Pi to apply your changes.

Open the Terminal and run `sudo raspi-config`.

Use the keyboard to navigate to and select `1 System Options > S5 Boot`.

Choose between:

`B1 Console Text console`

`B2 Desktop Desktop GUI`

Select `<OK>` to continue.

Reboot your Raspberry Pi to apply your changes.

## configuration:boot-behaviour-configure-splash-screens:001

Configuration > Boot behaviour > Configure splash screens

Raspberry Pi OS can display two types of splash screen during boot:

A standard Plymouth splash screen. This is a graphical boot that you can turn on or off. If the standard Plymouth splash screen is turned off, the system shows text-based console log messages instead.

A custom early boot splash screen. A fullscreen image that appears before the standard Plymouth splash screen, replacing the Raspberry Pi logos.

## configuration:boot-behaviour-configure-splash-screens-show-or-remove-the-plymouth-splash-screen:001

Configuration > Boot behaviour > Configure splash screens > Show or remove the Plymouth splash screen

You can choose whether to show the Raspberry Pi graphical splash screen instead of console log messages (text) on boot using either the desktop GUI or the interactive `raspi-config` TUI.

Desktop

raspi-config

Select the Raspberry Pi icon in the top-left corner of the taskbar and then go to Preferences > Control Centre.

Open the System tab in the left-side menu.

Use the toggle next to Splash Screen to add or remove the graphical splash screen at boot.

Select Close in the bottom-right corner of the Control Centre.

Open the Terminal and run `sudo raspi-config`.

Use the keyboard to navigate to and select `1 System Options > S7 Splashscreen`.

Select `Yes` or `No` in response to the question Would you like to show the splash screen at boot?

Selecting `Yes` keeps the splash screen in the boot sequence.

Selecting `No` removes the splash screen from the boot sequence.

Select `<OK>` and then `<Finish>` when you’re done.

## configuration:boot-behaviour-configure-splash-screens-customise-the-early-boot-splash-screen:001

Configuration > Boot behaviour > Configure splash screens > Customise the early boot splash screen

The early boot splash screen is a fullscreen image that appears in the initial seconds of the boot process, appearing before the standard Plymouth splash screen. It provides visual feedback that the system is loading; you can choose whether to show this screen and you can customise it.

The fullscreen splash image must meet the following file requirements:

Maximum dimensions. 1920 × 1080 pixels.

If the image is smaller than the screen, the remaining area around your image is filled with a solid color taken from the top-left pixel of your image `(0, 0)`.

Scaling isn’t applied. If the screen is smaller than the image, the image is clipped and centred.

Maximum colours. 224 unique colours.

Colour depth. 24-bit (8 bits per channel, no alpha channel).

Format. Uncompressed TGA.

You can use ImageMagick’s `convert` command to convert an image to the TGA format expected by the kernel. For example, to convert `image.png` to a suitably-formatted `splash-image.tga` file:

## configuration:boot-behaviour-configure-splash-screens-customise-the-early-boot-splash-screen:002

Configuration > Boot behaviour > Configure splash screens > Customise the early boot splash screen

$ sudo apt install imagemagick
$ convert image.png -colors 224 -depth 8 -type TrueColor -alpha off -compress none -define tga:bits-per-sample=8 splash-image.tga

There are two ways to enable a fullscreen splash image on your Raspberry Pi. Depending on your technical expertise, you can either:

Use the APT package. This method is more straightforward, allowing you to enable the splash screen with minimal configuration. You install a pre-made package (`rpi-splash-screen-support`) that automates most of the setup. It copies your image, sets kernel parameters, and configures the system for you.

Edit the `cmdline.txt` system file. This method is more technical, but gives you control over every step. You manually configure the splash image on the command line and then update your `initramfs` to contain the splash image.

## configuration:boot-behaviour-configure-splash-screens-customise-the-early-boot-splash-screen-use-the-apt-package:001

Configuration > Boot behaviour > Configure splash screens > Customise the early boot splash screen > Use the APT package

Install the `rpi-splash-screen-support` package to simplify the set up of fullscreen splash images. The package provides the `configure-splash` tool, which sets the necessary kernel parameters and updates your `initramfs`.

Install the package using the following command:

$ sudo apt install rpi-splash-screen-support

After the APT package is installed, run the following command to configure your splash image, replacing `<splash-image.tga>` with the name or path of the image file. This path can be relative or absolute:

$ sudo configure-splash <splash-image.tga>

Run the following command to reboot your Raspberry Pi and see the splash image:

$ sudo reboot

If the image appears upside down when booting, edit the `convert` command to add the `-flip` flag before the `splash-image.tga`. Then run `configure-splash` to update the image with the correct orientation.

## configuration:boot-behaviour-configure-splash-screens-customise-the-early-boot-splash-screen-edit-the-cmdline-txt-system-file:001

Configuration > Boot behaviour > Configure splash screens > Customise the early boot splash screen > Edit the cmdline.txt system file

The following method requires editing system files and manually updating the `initramfs`.

Use the following command to open `/boot/firmware/cmdline.txt` in a text editor as an administrator:

$ sudo nano /boot/firmware/cmdline.txt

Disable on-screen console messages to prevent boot messages from covering your splash image. Edit `cmdline.txt` to remove the following:

`console=tty1`.

`quiet` (if present).

Edit `cmdline.txt` to add the following parameters:

`fullscreen_logo_name=logo.tga fullscreen_logo=1` to enable fullscreen splash.

`vt.global_cursor_default=0` to remove the flashing cursor in the splash image.

Your entry should end with something like the following:

fullscreen_logo_name=logo.tga fullscreen_logo=1 vt.global_cursor_default=0

Place the image file in the correct location.

The kernel expects the image file in `/lib/firmware`.

## configuration:boot-behaviour-configure-splash-screens-customise-the-early-boot-splash-screen-edit-the-cmdline-txt-system-file:002

Configuration > Boot behaviour > Configure splash screens > Customise the early boot splash screen > Edit the cmdline.txt system file

The TGA file is read from the `initramfs` during boot.

The filename must match fullscreen_logo_name in `cmdline.txt`.

For example code for embedding TGA images in `initramfs`, see the Raspberry Pi splash screen support tool in GitHub.

Note | Step 2 doesn’t prevent `getty` from launching a login prompt. Your splash image appears during boot, but when the system is ready for login, the console takes over, and the splash disappears. `getty` clears the splash screen and writes the login prompt over it when the system is ready.

## configuration:boot-behaviour-configure-the-kernel-command-line:001

Configuration > Boot behaviour > Configure the kernel command line

When a Raspberry Pi (or any Linux system) boots, the kernel is given a set of startup parameters called the kernel command line. The kernel command line allows you to configure various aspects of the system, from troubleshooting USB lag to customising your display resolution.

## configuration:boot-behaviour-configure-the-kernel-command-line-access-and-edit-cmdline-txt:001

Configuration > Boot behaviour > Configure the kernel command line > Access and edit cmdline.txt

The Linux kernel receives a set of parameters during boot. On a Raspberry Pi, these are stored in a specific file in the boot partition called `cmdline.txt`. Use the following command to modify the boot parameters:

$ sudo nano /boot/firmware/cmdline.txt

Important | All parameters in `cmdline.txt` must stay on the same single line. Don’t use newlines or press Enter or Return on your keyboard between commands because the kernel ignores anything after the first line.

## configuration:boot-behaviour-configure-the-kernel-command-line-view-current-settings:001

Configuration > Boot behaviour > Configure the kernel command line > View current settings

Use the following command to view the Linux kernel’s current boot parameters:

$ cat /proc/cmdline

This reads a specific file in `/proc` that reflects the live kernel state. This might not exactly match your original `cmdline.txt`. This is because Raspberry Pi firmware makes changes to the kernel command line before launching the kernel.

## configuration:boot-behaviour-configure-the-kernel-command-line-define-core-parameters:001

Configuration > Boot behaviour > Configure the kernel command line > Define core parameters

The following standard entries define how your Raspberry Pi identifies its hardware and loads the operating system.

Standard entry | Description | Notes
`console` | Defines where boot messages are sent. | There are usually two entries: `console=serial0,115200` (serial mode) `console=tty1` (main screen)

Standard entry | Description | Notes
`root` | Defines the location of the root filesystem (where the OS lives). | For example, `root=/dev/mmcblk0p2` means multimedia card block-device 0, partition 2 (for the second partition on the microSD card).

Standard entry | Description | Notes
`rootfstype` | Specifies the format of the partition (the type of filesystem the `rootfs` uses). | For example, `rootfstype=ext4`.

Standard entry | Description | Notes
quiet | Sets the default kernel log level to `KERN_WARNING`. | This suppresses all but very serious log messages during boot.

## configuration:boot-behaviour-configure-the-kernel-command-line-additional-kernel-command-line-entries:001

Configuration > Boot behaviour > Configure the kernel command line > Additional kernel command line entries

This section contains some of the other entries you can use in the kernel command line. This list is not exhaustive.

Entry | Description
`splash` | Tells the boot to use a splash screen through the Plymouth module.

Entry | Description
`plymouth.ignore-serial-consoles` | Normally, Plymouth suppresses boot messages on serial consoles. This entry forces Plymouth to ignore serial consoles so boot messages remain visible.

Entry | Description
`dwc_otg.lpm_enable=0` | Disables Link Power Management (LPM) in the `dwc_otg` USB driver used by the processor’s USB controller. On Raspberry Pi 4 and later, this controller only affects the USB-C power input and not the USB-A ports.

Entry | Description
`dwc_otg.speed=1` | Sets the USB controller speed to full speed (USB 1.0). Useful for troubleshooting USB issues but slower than high speed (USB 2.0). Only use this entry when diagnosing problems.

## configuration:boot-behaviour-configure-the-kernel-command-line-additional-kernel-command-line-entries:002

Configuration > Boot behaviour > Configure the kernel command line > Additional kernel command line entries

Entry | Description
`smsc95xx.turbo_mode` | Applicable only to Raspberry Pi 1B, 1B+, 2B, 3B, and 3B+. Enables or disables turbo mode for the wired Ethernet driver. Setting `smsc95xx.turbo_mode=N` disables turbo mode.

Entry | Description
`usbhid.mousepoll` | Adjusts mouse polling interval. Setting `usbhid.mousepoll=0` might help with slow or erratic wireless mice.

Entry | Description
`drm.edid_firmware=HDMI-A-1:edid/your_edid.bin` | Overrides the monitor’s built-in EDID using a custom EDID file located in `/usr/lib/firmware/edid/`.

