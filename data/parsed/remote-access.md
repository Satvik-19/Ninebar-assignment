# Remote access

## remote-access:network-boot-your-raspberry-pi:001

Remote access > Network boot your Raspberry Pi

You can set up a DHCP/TFTP server which allows you to boot a Raspberry Pi 3 or later from the network.

The instructions assume that you have an existing home network, and that you want to use a Raspberry Pi for the server. You will also need an additional Raspberry Pi 3 or 4 as a client to be booted. Only one SD Card is needed because the client will be booted from the server after the initial client configuration.

Note | Due to the huge range of networking devices and routers available, we can’t guarantee that network booting will work with any device. We have had reports that, if you cannot get network booting to work, disabling STP frames on your network might help.

## remote-access:network-boot-your-raspberry-pi-configure-a-network-boot-client-raspberry-pi-3-model-b:001

Remote access > Network boot your Raspberry Pi > Configure a network boot client > Raspberry Pi 3 Model B

Note | This section only applies to the Raspberry Pi 3 Model B, as network boot is enabled on the Raspberry Pi 3 Model B+ at the factory.

Before the Raspberry Pi 3 Model B can network boot it needs to be booted from an SD card with a config option to enable USB boot mode. This sets a bit in the OTP (One Time Programmable) memory in the Raspberry Pi SoC that enables network booting. When this is done, the Raspberry Pi 3B attempts to boot from USB, and from the network, if it can’t boot from the SD card.

Install Raspberry Pi OS Lite, or Raspberry Pi OS with desktop, on the SD card in the usual fashion. Next, enable USB boot mode with the following command:

$ echo program_usb_boot_mode=1 | sudo tee -a /boot/firmware/config.txt

## remote-access:network-boot-your-raspberry-pi-configure-a-network-boot-client-raspberry-pi-3-model-b:002

Remote access > Network boot your Raspberry Pi > Configure a network boot client > Raspberry Pi 3 Model B

This adds `program_usb_boot_mode=1` to the end of `/boot/firmware/config.txt`. Reboot the Raspberry Pi with `sudo reboot`. After the client Raspberry Pi has rebooted, check that the OTP has been programmed with:

$ vcgencmd otp_dump | grep 17:
17:3020000a

Ensure the output `0x3020000a` is correct.

The client configuration is almost done. As a final step, disable USB booting. Run the following command:

$ sudo nano /boot/firmware/config.txt

Remove the line that contains the text `program_usb_boot_mode=1`. Finally, shut the client Raspberry Pi down with `sudo poweroff`.

## remote-access:network-boot-your-raspberry-pi-configure-a-network-boot-client-raspberry-pi-4-model-b:001

Remote access > Network boot your Raspberry Pi > Configure a network boot client > Raspberry Pi 4 Model B

Network boot can be enabled on the Raspberry Pi 4 using the `raspi-config` tool. First, run `raspi-config` as follows:

$ sudo raspi-config

Within `raspi-config`, choose `Advanced Options`, then `Boot Order`, then `Network Boot`. You must then reboot the device for the change to the boot order to be programmed into the bootloader EEPROM. Atfer the Raspberry Pi reboots, check that the boot order is now `0xf21`:

$ vcgencmd bootloader_config

For further details of configuring the Raspberry Pi 4 bootloader, see Raspberry Pi Bootloader Configuration.

## remote-access:network-boot-your-raspberry-pi-ethernet-mac-address:001

Remote access > Network boot your Raspberry Pi > Ethernet MAC address

Before configuring network boot, make a note of the serial number and mac address so that the board can be identified by the TFTP/DHCP server.

On Raspberry Pi 4 and later flagship models, the MAC address is programmed at manufacture and there is no link between the MAC address and serial number. Both the MAC address and serial numbers are displayed on the bootloader HDMI diagnostics screen.

To find the Ethernet MAC address, run the following command:

$ ethtool -P eth0

To find the serial number, run the following command:

$ grep Serial /proc/cpuinfo | cut -d ' ' -f 2 | cut -c 9-16

## remote-access:network-boot-using-ipv6:001

Remote access > Network boot using IPv6

There are 4 stages to booting a Raspberry Pi computer over the network:

The bootloader negotiates to get an IP address and the details of a TFTP server using DHCP.

The bootloader loads the firmware through TFTP and hands over the boot process to the firmware, passing it the details of the network.

The firmware loads the kernel and command line through TFTP.

The kernel boots the rest of the system, loading the root filesystem (rootfs) through NFS or some other mechanism.

The bootloader and firmware (stages 1 to 3) have been enhanced to support booting over IPv6.

Important | IPv6 netboot is an experimental alpha feature and depending on feedback, we might need to change how it works in future. This only works on Raspberry Pi 4 and Compute Module 4.

## remote-access:network-boot-using-ipv6-how-it-works:001

Remote access > Network boot using IPv6 > How it works

To boot through IPv6 you need an updated version of the firmware (for example, `start4.elf`) and the bootloader. Using the latest release of Raspberry Pi OS and the latest stable bootloader should be sufficient.

Note | The commonly used `dnsmasq` DHCP server doesn’t currently support the network boot parameters required for IPv6 network boot, so for the time being you will have to use a different DHCP server such as ISC DHCP.

To mount `rootfs` over the network the IPv4 netboot tutorial suggests using `nfsroot`. This doesn’t support IPv6, so another method is needed to mount `rootfs` over the network.

If your ISP and router don’t support IPv6 you will be limited in what you can do.

## remote-access:network-boot-using-ipv6-how-it-works-network-addresses:001

Remote access > Network boot using IPv6 > How it works > Network addresses

The first thing the bootloader does is send a router solicitation to get the details of the network. The router responds with an advertisement packet identifying its ethernet address, which the bootloader might need if the TFTP server is on a different network.

The router advertisement includes a flag which tells it whether to use stateful (managed) or stateless (unmanaged) configuration for its IP address. Stateless configuration means that the device configures its own IP address. Currently the bootloader generates an address derived from its ethernet MAC address and a network prefix supplied by the router.

If the router indicates that stateful configuration is enabled DHCP is used to obtain the IP address of the device. This involves the device sending a solicitation request to a DHCP server which responds with an advertisement. The client then requests the address before getting a reply acknowledgement from the server.

DHCP Servers and clients identify themselves with variable length DUID (Device Unique ID). On the Raspberry Pi this is derived from the MAC address (DUID_LL).

## remote-access:network-boot-using-ipv6-how-it-works-tftp-address:001

Remote access > Network boot using IPv6 > How it works > TFTP address

Whether using stateless or stateful configuration, the DHCP server is used to obtain the TFTP server address. This is encoded in the `BOOTFILE-URL` parameter. We send the client architecture type value `0x29` to identify a device.

See RFC 5970 and the IANA Dynamic Host Configuration Protocol for IPv6 documentation.

## remote-access:network-boot-using-ipv6-how-it-works-boot-process:001

Remote access > Network boot using IPv6 > How it works > Boot process

The device should now have an IP address and TFTP details. It downloads the firmware binary `start4.elf` from the TFTP server and continues running with this. The firmware is passed the IP address and TFTP server details so it can download the kernel and boot the rest of the system.

## remote-access:network-boot-using-ipv6-how-it-works-kernel-boot:001

Remote access > Network boot using IPv6 > How it works > Kernel Boot

With IPv4 netboot, `nfsroot` is used to mount `rootfs` over the network. This doesn’t support IPv6 so another solution is required. It might involve a small RAM file system that can mount the appropriate network location before switching to the proper `rootfs` contents.

Note | A mechanism to boot the Linux kernel with NFS through IPv6 is still to be demonstrated.

