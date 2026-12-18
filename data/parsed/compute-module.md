# Compute Module hardware

## compute-module:compute-modules:001

Compute Module hardware > Compute Modules

Raspberry Pi Compute Modules are system-on-module (SoM) variants of the flagship Raspberry Pi single-board computers (SBC). They’re designed for industrial and commercial applications, such as digital signage, thin clients, and process automation. Many developers and system designers choose Compute Modules over flagship Raspberry Pi models for their compact design, flexibility, and support for on-board eMMC storage.

## compute-module:compute-modules-memory-storage-and-wireless-variants:001

Compute Module hardware > Compute Modules > Memory, storage, and wireless variants

Raspberry Pi Compute Modules are available in several variants, differing in memory, embedded Multi-Media Card (eMMC) flash storage capacity (soldered onto the board), and wireless connectivity (Wi-Fi and Bluetooth).

Memory. Compute Modules 1, 3, and 3+ offer a fixed amount of RAM. Compute Modules 4, 4S, and 5 offer different amounts of RAM; for details about the available options, see the dedicated sections for each Compute Module model on this page.

Storage. Compute Modules 3, 3+, 4, 4S, and 5 offer different storage options, with later models offering more options and larger sizes than earlier models. Compute Module 1 offers a fixed 4 GB of storage. Storage is provided by eMMC flash memory, which provides persistent storage with low power consumption and built-in features that improve reliability. Variants with no on-board storage are referred to with the suffix Lite or L, for example, "CM5Lite" or "CM3L".

Wireless. Compute Modules 4 and 5 offer optional Wi-Fi and Bluetooth.

## compute-module:compute-modules-models:001

Compute Module hardware > Compute Modules > Models

The following table summarises Raspberry Pi Compute Modules in reverse chronological order, listing their SoC, GPU, CPU, and form factor for quick reference. For more information about each of these models, including memory and storage options, see the following dedicated sections on this page.

Model | Based on | SoC | GPU | CPU | Form factor
CM5 (2024) | Raspberry Pi 5 | Broadcom BCM2712 | VideoCore VII | 4 × Cortex-A76 at 2.4 GHz | Dual 100-pin connectors

Model | Based on | SoC | GPU | CPU | Form factor
CM4S (2022) | Raspberry Pi 4 Model B (in CM3 form factor) | Broadcom BCM2711 | VideoCore VI | 4 × Cortex-A72 at 1.5 GHz | DDR2 SODIMM

Model | Based on | SoC | GPU | CPU | Form factor
CM4 (2020) | Raspberry Pi 4 Model B | Broadcom BCM2711 | VideoCore VI | 4 × Cortex-A72 at 1.5 GHz | Dual 100-pin connectors

## compute-module:compute-modules-models:002

Compute Module hardware > Compute Modules > Models

Model | Based on | SoC | GPU | CPU | Form factor
CM3+ (2019) | Raspberry Pi 3 Model B+ | Broadcom BCM2837B0 | VideoCore IV | 4 × Cortex-A53 at 1.2 GHz | DDR2 SODIMM

Model | Based on | SoC | GPU | CPU | Form factor
CM3 (2017; discontinued October 2025) | Raspberry Pi 3 Model B | Broadcom BCM2837 | VideoCore IV | 4 × Cortex-A53 at 1.2 GHz | DDR2 SODIMM

Model | Based on | SoC | GPU | CPU | Form factor
CM1 (2014) | Raspberry Pi Model B | Broadcom BCM2835 | VideoCore IV | 1 × ARM1176JZF-S at 700 MHz | DDR2 SODIMM

Important | Compute Modules that use the physical DDR2 SODIMM form factor aren’t compatible with DDR2 SODIMM electrical specifications.

## compute-module:compute-modules-compute-module-5:001

Compute Module hardware > Compute Modules > Compute Module 5

Compute Module 5 (CM5) combines the core components of Raspberry Pi 5 with optional flash storage. Key features include:

Processor. Broadcom BCM2712.

Memory options. 2 GB, 4 GB, 8 GB, or 16 GB of RAM.

Storage options. 0 GB (CM5Lite), 16 GB, 32 GB, or 64 GB of eMMC flash memory.

Form factor. Two 100-pin high-density connectors for connecting to the companion carrier board.

CM5 uses the same form factor as CM4 and provides input/output (I/O) interfaces beyond those available on standard Raspberry Pi boards, offering expanded options for more complex systems and designs.

## compute-module:compute-modules-compute-module-4s:001

Compute Module hardware > Compute Modules > Compute Module 4S

Compute Module 4S (CM4S) combines the core components of Raspberry Pi 4 with optional flash storage. Key features include:

Processor. Broadcom BCM2711.

Memory options. 1 GB, 2 GB, 4 GB, or 8 GB of RAM.

Storage options. 0 GB (CM4SLite), 8 GB, 16 GB, 32 GB, or 64 GB of eMMC flash memory.

Connectivity options. Dual-band (either 2.4 GHz or 5 GHz) 802.11ac Wi-Fi (300 Mb/s) and Bluetooth (5 and BLE).

Form factor. Standard DDR2 SODIMM module.

Unlike CM4, CM4S retains the DDR2 SODIMM form factor used in CM1, CM3, and CM3+.

## compute-module:compute-modules-compute-module-4:001

Compute Module hardware > Compute Modules > Compute Module 4

Compute Module 4 (CM4) combines the core components of Raspberry Pi 4 with optional flash storage. Key features include:

Processor. Broadcom BCM2711.

Memory options. 1 GB, 2 GB, 4 GB, or 8 GB of RAM.

Storage options. 0 GB (CM4Lite), 8 GB, 16 GB, 32 GB, or 64 GB of eMMC flash memory.

Connectivity options. Dual-band (either 2.4 GHz or 5 GHz) 802.11ac Wi-Fi (300 Mb/s) and Bluetooth (5 and BLE).

Form factor. Two 100-pin high-density connectors for connecting to the companion carrier board.

Temperature range options. Operating temperature of -20°C to +85°C for standard variants or -40°C to +85°C for wider applications.

Unlike earlier modules (CM1, CM3, CM3+), CM4 moved away from the DDR2 SODIMM form factor to a dual 100-pin high-density connector layout, which results in a smaller physical footprint. This redesign supports the following additional features:

Dual HDMI connectors

PCIe support

Ethernet connector

## compute-module:compute-modules-compute-module-3:001

Compute Module hardware > Compute Modules > Compute Module 3+

Compute Module 3+ (CM3+) combines the core components of Raspberry Pi 3 Model B+ with optional flash storage. Key features include:

Processor. Broadcom BCM2837B0.

Memory. 1 GB of RAM.

Storage options. 0 GB (CM3+Lite) or 8 GB, 16 GB, 32 GB, or 64 GB of eMMC flash memory.

Form factor. Standard DDR2 SODIMM module.

## compute-module:compute-modules-compute-module-3:002

Compute Module hardware > Compute Modules > Compute Module 3

Important | Raspberry Pi Compute Module 3 (CM3) and Compute Module 3 Lite (CM3Lite) have reached End-of-Life (EoL) due to the discontinuation of the core SoC used in these products. The official EoL date was 16 October 2025. The closest equivalent to CM3 is Raspberry Pi Compute Module 3+, which offers the same mechanical footprint, improved thermal design, and a BCM2837B0 processor, and so is recommended for existing designs. For new designs requiring the SODIMM form factor, we recommend Compute Module 4S. For all other new designs, we recommend Compute Module 4 or Compute Module 5. For more information, see the official Obsolescence Notice.

Compute Module 3 (CM3) combines the core components of Raspberry Pi 3 with an optional 4 GB of flash storage. Key features include:

Processor. Broadcom BCM2837.

Memory. 1 GB of RAM.

Storage options. 0 GB (CM3Lite) or 4 GB of eMMC flash memory.

Form factor. Standard DDR2 SODIMM module.

## compute-module:compute-modules-compute-module-1:001

Compute Module hardware > Compute Modules > Compute Module 1

Compute Module 1 (CM1) combines the core components of Raspberry Pi Model B with 4 GB of flash storage. Key features include:

Processor. Broadcom BCM2835.

Memory. 512 MB of RAM.

Storage. 4 GB of eMMC flash memory.

Form factor. Standard DDR2 SODIMM module.

## compute-module:compute-module-eeprom-bootloader:001

Compute Module hardware > Compute Module EEPROM bootloader

Since Compute Module 4, Compute Modules use an EEPROM bootloader. This bootloader lives in a small segment of on-board storage instead of the boot partition. As a result, it requires different procedures to update. Before using a Compute Module with an EEPROM bootloader in production, always follow these best practices:

Select a specific bootloader release. Verify that every Compute Module you use has that release. The version in the `usbboot` repo is always a recent stable release.

Configure the boot device by setting the `BOOT_ORDER` .

Enable hardware write-protection on the bootloader EEPROM to ensure that the bootloader can’t be modified on inaccessible products (such as remote or embedded devices).

## compute-module:compute-module-eeprom-bootloader-flash-compute-module-bootloader-eeprom:001

Compute Module hardware > Compute Module EEPROM bootloader > Flash Compute Module bootloader EEPROM

To flash the bootloader EEPROM:

Set up the hardware as you would when flashing the eMMC, but ensure `EEPROM_nWP` is not pulled low.

Run the following command to write `recovery/pieeprom.bin` to the bootloader EEPROM:

$ ./rpiboot -d recovery

When complete, `EEPROM_nWP` can be pulled low again.

## compute-module:compute-module-eeprom-bootloader-flash-storage-devices-other-than-sd-cards:001

Compute Module hardware > Compute Module EEPROM bootloader > Flash storage devices other than SD cards

The Linux-based `mass-storage-gadget64` supports flashing of NVMe, eMMC, and USB block devices. `mass-storage-gadget64` writes devices faster than the firmware-based `rpiboot` mechanism, and also provides a UART console to the device for debugging.

`usbboot` also includes a number of extensions that enable you to provision secure-boot or launch custom Linux initramfs images.

## compute-module:compute-module-eeprom-bootloader-update-the-compute-module-bootloader:001

Compute Module hardware > Compute Module EEPROM bootloader > Update the Compute Module bootloader

On Compute Modules with an EEPROM bootloader, ROM never runs `recovery.bin` from SD/eMMC. These Compute Modules disable the `rpi-eeprom-update` service by default, because eMMC is not removable and an invalid `recovery.bin` file could prevent the system from booting.

You can override this behaviour with `self-update` mode. In `self-update` mode, you can update the bootloader from USB MSD or network boot.

Warning | `self-update` mode does not update the bootloader atomically. If a power failure occurs during an EEPROM update, you could corrupt the EEPROM.

## compute-module:compute-module-eeprom-bootloader-modify-the-bootloader-configuration:001

Compute Module hardware > Compute Module EEPROM bootloader > Modify the bootloader configuration

To modify the Compute Module EEPROM bootloader configuration:

Navigate to the `usbboot/recovery` directory.

If you require a specific bootloader release, replace `pieeprom.original.bin` with the equivalent from your bootloader release.

Edit the default `boot.conf` bootloader configuration file to define a `BOOT_ORDER`:

For network boot, use `BOOT_ORDER=0xf2`.

For SD/eMMC boot, use `BOOT_ORDER=0xf1`.

For USB boot failing over to eMMC, use `BOOT_ORDER=0xf15`.

For NVMe boot, use `BOOT_ORDER=0xf6`.

Run `./update-pieeprom.sh` to generate a new EEPROM image `pieeprom.bin` image file.

If you require EEPROM write-protection, add `eeprom_write_protect=1` to `/boot/firmware/config.txt`.

When enabled in software, you can lock hardware write-protection by pulling the `EEPROM_nWP` pin low.

## compute-module:compute-module-eeprom-bootloader-modify-the-bootloader-configuration:002

Compute Module hardware > Compute Module EEPROM bootloader > Modify the bootloader configuration

Run the following command to write the updated `pieeprom.bin` image to EEPROM:

$ ../rpiboot -d .

## compute-module:wire-peripherals:001

Compute Module hardware > Wire peripherals

This guide helps developers wire up peripherals to the Compute Module pins, and explains how to enable these peripherals in software.

Most of the pins of the SoC, including the GPIO, two CSI camera interfaces, two DSI display interfaces, and HDMI are available for wiring. You can can usually leave unused pins disconnected.

Compute Modules that come in the DDR2 SODIMM form factor are physically compatible with any DDR2 SODIMM socket. However, the pinout is not the same as SODIMM memory modules.

To use a Compute Module, a user must design a motherboard that:

provides power to the Compute Module (3.3V and 1.8V at minimum)

connects the pins to the required peripherals for the user’s application

This guide first explains the boot process and how Device Tree describes attached hardware.

Then, we’ll explain how to attach an I2C and an SPI peripheral to an IO Board. Finally, we’ll create the Device Tree files necessary to use both peripherals with Raspberry Pi OS.

## compute-module:wire-peripherals-bcm283x-gpios:001

Compute Module hardware > Wire peripherals > BCM283x GPIOs

BCM283x has three banks of general-purpose input/output (GPIO) pins: 28 pins on Bank 0, 18 pins on Bank 1, and 8 pins on Bank 2, for a total of 54 pins. These pins can be used as true GPIO pins: software can set them as inputs or outputs, read and/or set state, and use them as interrupts. They also can run alternate functions such as I2C, SPI, I2S, UART, SD card, and others.

You can use Bank 0 or Bank 1 on any Compute Module. Don’t use Bank 2: it controls eMMC, HDMI hot plug detect, and ACT LED/USB boot control.

Use `pinctrl` to check the voltage and function of the GPIO pins to see if your Device Tree is working as expected.

## compute-module:wire-peripherals-bcm283x-boot-process:001

Compute Module hardware > Wire peripherals > BCM283x boot process

BCM283x devices have a VideoCore GPU and Arm CPU cores. The GPU consists of a DSP processor and hardware accelerators for imaging, video encode and decode, 3D graphics, and image compositing.

In BCM283x devices, the DSP core in the GPU boots first. It handles setup before booting up the main Arm processors.

Raspberry Pi BCM283x devices have a three-stage boot process:

The GPU DSP comes out of reset and executes code from the small internal boot ROM. This code loads a second-stage bootloader through an external interface. This code first looks for a second-stage boot loader on the boot device called `bootcode.bin` on the boot partition. If no boot device is found or `bootcode.bin` is not found, the boot ROM waits in USB boot mode for a host to provide a second-stage boot loader (`usbbootcode.bin`).

## compute-module:wire-peripherals-bcm283x-boot-process:002

Compute Module hardware > Wire peripherals > BCM283x boot process

The second-stage boot loader is responsible for setting up the LPDDR2 SDRAM interface and other critical system functions. When set up, the second-stage boot loader loads and executes the main GPU firmware (`start.elf`).

`start.elf` handles additional system setup and boots up the Arm processor subsystem. It contains the GPU firmware. The GPU firmware first reads `dt-blob.bin` to determine initial GPIO pin states and GPU-specific interfaces and clocks, then parses `config.txt`. It then loads a model-specific Arm device tree file and any Device Tree overlays specified in `config.txt` before starting the Arm subsystem and passing the Device Tree data to the booting Linux kernel.

## compute-module:wire-peripherals-device-tree:001

Compute Module hardware > Wire peripherals > Device Tree

Linux Device Tree for Raspberry Pi encodes information about hardware attached to a system as well as the drivers used to communicate with that hardware.

Note | Raspberry Pi Compute Module 5 requires updated device tree support and kernel drivers. When transitioning from CM4 to CM5, use Raspberry Pi OS Bookworm or later, kernel 6.12.x or later, and firmware from 10 March 2025 or later.

The boot partition contains several binary Device Tree (`.dtb`) files. The Device Tree compiler creates these binary files using human-readable Device Tree descriptions (`.dts`).

The boot partition contains two different types of Device Tree files. One is used by the GPU only; the rest are standard Arm Device Tree files for each of the BCM283x-based Raspberry Pi products:

`dt-blob.bin` (used by the GPU)

`bcm2708-rpi-b.dtb` (used for Raspberry Pi 1 Models A and B)

`bcm2708-rpi-b-plus.dtb` (used for Raspberry Pi 1 Models B+ and A+)

## compute-module:wire-peripherals-device-tree:002

Compute Module hardware > Wire peripherals > Device Tree

`bcm2709-rpi-2-b.dtb` (used for Raspberry Pi 2 Model B)

`bcm2710-rpi-3-b.dtb` (used for Raspberry Pi 3 Model B)

`bcm2711-rpi-4-b.dtb` (used for Raspberry Pi 4 Model B)

`bcm2712-rpi-5-b.dtb` (used for Raspberry Pi 5)

`bcm2708-rpi-cm.dtb` (used for Raspberry Pi Compute Module 1)

`bcm2710-rpi-cm3.dtb` (used for Raspberry Pi Compute Module 3)

`bcm2711-rpi-cm4.dtb` (used for Raspberry Pi Compute Module 4; if not found, `bcm2711-rpi-4-b.dtb` is used instead)

## compute-module:wire-peripherals-device-tree:003

Compute Module hardware > Wire peripherals > Device Tree

`bcm2712-rpi-cm5.dtb` (used for Raspberry Pi Compute Module 5. If the CM5 device tree file is not found, the Raspberry Pi 5 device tree file (`bcm2712-rpi-5-b.dtb`) is used instead)

During boot, the user can specify a specific Arm Device Tree to use by setting the `device_tree` parameter in `config.txt`. For example, the line `device_tree=mydt.dtb` in `config.txt` specifies an Arm Device Tree in a file named `mydt.dtb`.

You can create a full Device Tree for a Compute Module product, but we recommend using overlays instead. Overlays add descriptions of non-board-specific hardware to the base Device Tree. This includes GPIO pins used and their function, as well as the devices attached, so that the correct drivers can be loaded. The bootloader merges overlays with the base Device Tree before passing the Device Tree to the Linux kernel. Occasionally the base Device Tree changes, usually in a way that will not break overlays.

## compute-module:wire-peripherals-device-tree:004

Compute Module hardware > Wire peripherals > Device Tree

Use the `dtoverlay` parameter in `config.txt` to load Device Tree overlays. Raspberry Pi OS assumes that all overlays are located in the `/overlays` directory and use the suffix `-overlay.dtb`. For example, the line `dtoverlay=myoverlay` loads the overlay `/overlays/myoverlay-overlay.dtb`.

To wire peripherals to a Compute Module, describe all hardware attached to the Bank 0 and Bank 1 GPIOs in an overlay. This allows you to use standard Raspberry Pi OS images, since the overlay is merged into the standard base Device Tree. Alternatively, you can define a custom Device Tree for your application, but you won’t be able to use standard Raspberry Pi OS images. Instead, you must create a modified Raspberry Pi OS image that includes your custom device tree for every OS update you wish to distribute. If the base overlay changes, you might need to update your customised Device Tree.

## compute-module:wire-peripherals-dt-blob-bin:001

Compute Module hardware > Wire peripherals > dt-blob.bin

When `start.elf` runs, it first reads `dt-blob.bin`. This is a special form of Device Tree blob which tells the GPU how to set up the GPIO pin states.

`dt-blob.bin` contains information about GPIOs and peripherals controlled by the GPU, instead of the SoC. For example, the GPU manages Camera Modules. The GPU needs exclusive access to an I2C interface and a couple of pins to talk to a Camera Module.

On most Raspberry Pi models, I2C0 is reserved for exclusive GPU use. `dt-blob.bin` defines the GPIO pins used for I2C0.

By default, `dt-blob.bin` does not exist. Instead, `start.elf` includes a built-in version of the file. Many Compute Module projects provide a custom `dt-blob.bin` which overrides the default built-in file.

`dt-blob.bin` specifies:

the pin used for HDMI hot plug detect

GPIO pins used as a GPCLK output

an ACT LED that the GPU can use while booting

## compute-module:wire-peripherals-dt-blob-bin:002

Compute Module hardware > Wire peripherals > dt-blob.bin

`minimal-cm-dt-blob.dts` is an example `.dts` device tree file. It sets up HDMI hot plug detection, an ACT LED, and sets all other GPIOs as inputs with default pulls.

To compile `minimal-cm-dt-blob.dts` to `dt-blob.bin`, use the Device Tree compiler `dtc`. To install `dtc` on a Raspberry Pi, run the following command:

$ sudo apt install device-tree-compiler

Then, run the follow command to compile `minimal-cm-dt-blob.dts` into `dt-blob.bin`:

$ dtc -I dts -O dtb -o dt-blob.bin minimal-cm-dt-blob.dts

For more information, see our guide to creating `dt-blob.bin`.

## compute-module:wire-peripherals-arm-linux-device-tree:001

Compute Module hardware > Wire peripherals > Arm Linux Device Tree

After `start.elf` reads `dt-blob.bin` and sets up the initial pin states and clocks, it reads `config.txt`, which contains many other options for system setup.

After reading `config.txt`, `start.elf` reads a model-specific Device Tree file. For instance, Compute Module 3 uses `bcm2710-rpi-cm.dtb`. This file is a standard Arm Linux Device Tree file that details hardware attached to the processor. It enumerates:

what and where peripheral devices exist

which GPIOs are used

what functions those GPIOs have

what physical devices are connected

This file sets up the GPIOs by overwriting the pin state in `dt-blob.bin` if it is different. It will also try to load drivers for the specific devices.

The model-specific Device Tree file contains disabled entries for peripherals. It contains no GPIO pin definitions other than the eMMC/SD Card peripheral which has GPIO defs and always uses the same pins.

## compute-module:wire-peripherals-device-tree-source-and-compilation:001

Compute Module hardware > Wire peripherals > Device Tree source and compilation

The Raspberry Pi OS image provides compiled `dtb` files, but the source `dts` files live in the Raspberry Pi Linux kernel branch. Look for `rpi` in the file names.

Default overlay `dts` files live at `arch/arm/boot/dts/overlays`. These overlay files are a good starting point for creating your own overlays. To compile these `dts` files to `dtb` files, use the Device Tree compiler `dtc`.

When building your own kernel, the build host requires the Device Tree compiler in `scripts/dtc`. To build your overlays automatically, add them to the `dtbs` make target in `arch/arm/boot/dts/overlays/Makefile`.

## compute-module:wire-peripherals-device-tree-debugging:001

Compute Module hardware > Wire peripherals > Device Tree debugging

When booting the Linux kernel, the GPU provides a fully assembled Device Tree created using the base `dts` and any overlays. This full tree is available through the Linux `proc` interface in `/proc/device-tree`. Nodes become directories and properties become files.

You can use `dtc` to write this out as a human readable `dts` file for debugging. To see the fully assembled device tree, run the following command:

$ dtc -I fs -O dts -o proc-dt.dts /proc/device-tree

`pinctrl` provides the status of the GPIO pins. If something seems to be going awry, try dumping the GPU log messages:

$ sudo vclog --msg

Tip | To include even more diagnostics in the output, add `dtdebug=1` to `config.txt`.

Use the Device Tree Raspberry Pi forum to ask Device Tree-related questions or report an issue.

## compute-module:wire-peripherals-examples:001

Compute Module hardware > Wire peripherals > Examples

The following examples use an IO Board with peripherals attached by jumper wires. We assume a CM1+CMIO or CM3+CMIO3, running a clean install of Raspberry Pi OS Lite. The examples here require internet connectivity, so we recommend a USB hub, keyboard, and wireless LAN or Ethernet dongle plugged into the IO Board USB port.

## compute-module:wire-peripherals-examples-attach-an-i2c-rtc-to-bank-1-pins:001

Compute Module hardware > Wire peripherals > Examples > Attach an I2C RTC to Bank 1 pins

In this example, we wire an NXP PCF8523 real time clock (RTC) to the IO Board Bank 1 GPIO pins: 3V3, GND, I2C1_SDA on GPIO44 and I2C1_SCL on GPIO45.

Download `minimal-cm-dt-blob.dts` and copy it to the boot partition in `/boot/firmware/`.

Edit `minimal-cm-dt-blob.dts` and change the pin states of GPIO44 and 45 to be I2C1 with pull-ups:

$ sudo nano /boot/firmware/minimal-cm-dt-blob.dts

Replace the following lines:

pin@p44 { function = "input"; termination = "pull_down"; }; // DEFAULT STATE WAS INPUT NO PULL
pin@p45 { function = "input"; termination = "pull_down"; }; // DEFAULT STATE WAS INPUT NO PULL

With the following pull-up definitions:

## compute-module:wire-peripherals-examples-attach-an-i2c-rtc-to-bank-1-pins:002

Compute Module hardware > Wire peripherals > Examples > Attach an I2C RTC to Bank 1 pins

pin@p44 { function = "i2c1"; termination = "pull_up"; }; // SDA1
pin@p45 { function = "i2c1"; termination = "pull_up"; }; // SCL1

We could use this `dt-blob.dts` with no changes, because the Linux Device Tree re-configures these pins during Linux kernel boot when the specific drivers load. However, if you configure `dt-blob.dts`, the GPIOs reach their final state as soon as possible during the GPU boot stage. In some cases, pins must be configured at GPU boot time so they are in a specific state when Linux drivers are loaded. For example, a reset line might need to be held in the correct orientation.

Run the following command to compile `dt-blob.bin`:

$ sudo dtc -I dts -O dtb -o /boot/firmware/dt-blob.bin /boot/firmware/minimal-cm-dt-blob.dts

## compute-module:wire-peripherals-examples-attach-an-i2c-rtc-to-bank-1-pins:003

Compute Module hardware > Wire peripherals > Examples > Attach an I2C RTC to Bank 1 pins

Download `example1-overlay.dts`, copy it to the boot partition in `/boot/firmware/`, then compile it with the following command:

$ sudo dtc -@ -I dts -O dtb -o /boot/firmware/overlays/example1.dtbo /boot/firmware/example1-overlay.dts

The `-@` flag compiles `dts` files with external references. It is usually necessary.

Add the following line to `/boot/firmware/config.txt`:

dtoverlay=example1

Finally, reboot with `sudo reboot`.

After reboot, you see an `rtc0` entry in `/dev`. Run the following command to view the hardware clock time:

$ sudo hwclock

## compute-module:wire-peripherals-examples-attach-an-enc28j60-spi-ethernet-controller-on-bank-0:001

Compute Module hardware > Wire peripherals > Examples > Attach an ENC28J60 SPI Ethernet controller on Bank 0

In this example, we use an overlay already defined in `/boot/firmware/overlays` to add an ENC28J60 SPI Ethernet controller to Bank 0. The Ethernet controller uses SPI pins CE0, MISO, MOSI and SCLK (GPIO8-11 respectively), GPIO25 for a falling edge interrupt, in addition to GND and 3.3V.

In this example, we won’t change `dt-blob.bin`. Instead, add the following line to `/boot/firmware/config.txt`:

dtoverlay=enc28j60

Reboot with `sudo reboot`.

If you now run `ifconfig` you should see an additional `eth<n>` entry for the ENC28J60 NIC. You should also have Ethernet connectivity. Run the following command to test your connectivity:

$ ping 8.8.8.8

Run the following command to show GPIO functions; GPIO8-11 should now provide ALT0 (SPI) functions:

$ pinctrl

## compute-module:attach-a-camera-module:001

Compute Module hardware > Attach a Camera Module

The Compute Module has two camera interfaces that use the Camera Serial Interface 2 (CSI-2) standard: CAM1 and CAM0. This section explains how to connect one or two Raspberry Pi cameras to a Compute Module using the CAM1 and CAM0 interfaces.

On the Compute Module 5 IO board (CM5IO), the camera connectors are combined camera and display connectors, labelled CAM/DISP1 and CAM/DISP0. On all other Compute Module IO boards, they’re labelled CAM1 and CAM0.

All Compute Module IO boards use the mini, 22-pin camera connector. To connect a camera to the connector, use one of the following:

The Raspberry Pi Standard – Mini camera cable.

A Compute Module Camera and Display Adaptor (CMCDA) board, which converts the mini, 22-pin connector on the IO board into a standard, 15-pin connector. Some Compute Module Development Kits include a CMCDA board. With a CMCDA board, use the Standard-Standard camera cable provided with your camera.

Note | Camera cables and display cables aren’t interchangeable. Make sure you use a camera cable.

For instructions on handling the camera and seating the cable in the connector, see Install a Raspberry Pi camera.

## compute-module:attach-a-camera-module-update-your-system:001

Compute Module hardware > Attach a Camera Module > Update your system

Before configuring a camera, ensure that your software is up to date:

$ sudo apt update
$ sudo apt full-upgrade

## compute-module:attach-a-camera-module-connect-one-camera:001

Compute Module hardware > Attach a Camera Module > Connect one camera

To connect a single camera to a Compute Module, complete the following steps:

Disconnect the Compute Module from power.

Connect the camera to the CAM1 port (CAM/DISP1 on CM5IO) using the Standard-Mini camera cable or a CMCDA board.

(CM5 only): Fit two jumpers on J6, as indicated on the silkscreen of the IO board.

(CM1, CM3, CM3+, and CM4S only): Connect the following GPIO pins with jumper cables:

`0` to `CD1_SDA`

`1` to `CD1_SCL`

`2` to `CAM1_I01`

`3` to `CAM1_I00`

Reconnect the Compute Module to power.

Remove (or comment out with the prefix `#`) the following lines, if they exist, in `/boot/firmware/config.txt`:

camera_auto_detect=1

dtparam=i2c_arm=on

## compute-module:attach-a-camera-module-connect-one-camera:002

Compute Module hardware > Attach a Camera Module > Connect one camera

(CM1, CM3, CM3+, and CM4S only): Add the following directive to `/boot/firmware/config.txt` to accommodate the swapped GPIO pin assignment on the IO board:

dtoverlay=cm-swap-i2c0

(CM1, CM3, CM3+, and CM4S only): Add the following directive to `/boot/firmware/config.txt` to assign GPIO 3 as the CAM1 regulator:

dtparam=cam1_reg

Add the appropriate directive to `/boot/firmware/config.txt` to manually configure the driver for your camera model:

Camera model | Directive
Camera Module 1 | `dtoverlay=ov5647`

Camera model | Directive
Camera Module 2 | `dtoverlay=imx219`

Camera model | Directive
Camera Module 3 | `dtoverlay=imx708`

Camera model | Directive
High Quality Camera | `dtoverlay=imx477`

Camera model | Directive
Global Shutter Camera | `dtoverlay=imx296`

Camera model | Directive
AI Camera | `dtoverlay=imx500`

## compute-module:attach-a-camera-module-connect-one-camera:003

Compute Module hardware > Attach a Camera Module > Connect one camera

Reboot your Compute Module with `sudo reboot`.

Run the following command to check the list of detected cameras:

$ rpicam-hello --list-cameras

The output lists your camera model, referred to by the driver directive in the previous table.

## compute-module:attach-a-camera-module-connect-two-cameras:001

Compute Module hardware > Attach a Camera Module > Connect two cameras

To connect two cameras to a Compute Module, complete the following steps:

Complete the steps in Connect one camera.

Disconnect the Compute Module from power.

Connect the second camera to the CAM0 port (CAM/DISP0 on CM5IO) using the Standard-Mini camera cable or a CMCDA board.

(CM1, CM3, CM3+, and CM4S only): Connect the following GPIO pins with jumper cables:

`28` to `CD0_SDA`

`29` to `CD0_SCL`

`30` to `CAM0_I01`

`31` to `CAM0_I00`

(CM4 only): To enable CAM0, connect the J6 GPIO pins with two vertical-orientation jumpers.

(CM5 only): CAM/DISP0 doesn’t need jumpers.

Reconnect the Compute Module to power.

(CM1, CM3, CM3+, and CM4S only): Add the following directive to `/boot/firmware/config.txt` to assign GPIO 31 as the CAM0 regulator:

dtparam=cam0_reg

## compute-module:attach-a-camera-module-connect-two-cameras:002

Compute Module hardware > Attach a Camera Module > Connect two cameras

Add the appropriate directive to `/boot/firmware/config.txt` to manually configure the driver for your camera model:

Camera model | Directive
Camera Module 1 | `dtoverlay=ov5647,cam0`

Camera model | Directive
Camera Module 2 | `dtoverlay=imx219,cam0`

Camera model | Directive
Camera Module 3 | `dtoverlay=imx708,cam0`

Camera model | Directive
High Quality Camera | `dtoverlay=imx477,cam0`

Camera model | Directive
Global Shutter Camera | `dtoverlay=imx296,cam0`

Reboot your Compute Module with `sudo reboot`.

Run the following command to check the list of detected cameras:

$ rpicam-hello --list-cameras

The output lists both camera models, referred to by the driver directives in the previous table.

## compute-module:attach-a-camera-module-software:001

Compute Module hardware > Attach a Camera Module > Software

To take pictures and record video with your cameras, use the `rpicam-apps` camera applications. For more information, see `rpicam-apps`.

## compute-module:attach-a-camera-module-software-specify-which-camera-to-use:001

Compute Module hardware > Attach a Camera Module > Software > Specify which camera to use

By default, `rpicam-apps` use the camera with index `0` in the list of detected cameras. To get the index value for each camera, run the following command:

## compute-module:attach-a-camera-module-software-specify-which-camera-to-use:002

Compute Module hardware > Attach a Camera Module > Software > Specify which camera to use

$ rpicam-hello --list-cameras
Available cameras
-----------------
0 : imx477 [4056x3040] (/base/soc/i2c0mux/i2c@1/imx477@1a)
    Modes: 'SRGGB10_CSI2P' : 1332x990 [120.05 fps - (696, 528)/2664x1980 crop]
           'SRGGB12_CSI2P' : 2028x1080 [50.03 fps - (0, 440)/4056x2160 crop]
                             2028x1520 [40.01 fps - (0, 0)/4056x3040 crop]
                             4056x3040 [10.00 fps - (0, 0)/4056x3040 crop]

1 : imx708 [4608x2592] (/base/soc/i2c0mux/i2c@0/imx708@1a)
    Modes: 'SRGGB10_CSI2P' : 1536x864 [120.13 fps - (768, 432)/3072x1728 crop]
                             2304x1296 [56.03 fps - (0, 0)/4608x2592 crop]
                             4608x2592 [14.35 fps - (0, 0)/4608x2592 crop]

## compute-module:attach-a-camera-module-software-specify-which-camera-to-use:003

Compute Module hardware > Attach a Camera Module > Software > Specify which camera to use

In this output:

`imx477` refers to a High Quality Camera with an index of `0`.

`imx708` refers to a Camera Module 3 with an index of `1`.

To use a specific camera, pass its index to the `--camera` option. For example, to use Camera Module 3, run the following command:

$ rpicam-hello --camera 1

For more information, see Use multiple cameras.

## compute-module:attach-a-camera-module-i2c-mapping-of-gpio-pins:001

Compute Module hardware > Attach a Camera Module > I2C mapping of GPIO pins

Camera drivers get their configuration from the device tree. The camera overlays use the `i2c_csi_dsi0` and `i2c_csi_dsi1` nodes, and the device tree file for each board maps these nodes to the correct I2C controller:

On CM1, CM3, CM3+, CM4S, and CM4, both camera connectors share one I2C controller, using different GPIO pins for each connector.

On CM5, each CAM/DISP connector has its own I2C controller.

The following table lists the GPIO pins that each Compute Module IO board uses for camera I2C:

IO board | CAM1 (CAM/DISP1 on CM5IO) | CAM0 (CAM/DISP0 on CM5IO)
CM5IO | GPIOs 0 and 1 (`i2c-0`), routed through J6 | GPIOs 38 and 39 (`i2c-10`)

## compute-module:attach-a-camera-module-i2c-mapping-of-gpio-pins:002

Compute Module hardware > Attach a Camera Module > I2C mapping of GPIO pins

IO board | CAM1 (CAM/DISP1 on CM5IO) | CAM0 (CAM/DISP0 on CM5IO)
CM4IO | GPIOs 44 and 45 (`i2c-10`) | GPIOs 0 and 1 (`i2c-0`)

IO board | CAM1 (CAM/DISP1 on CM5IO) | CAM0 (CAM/DISP0 on CM5IO)
CMIO and CMIO3 (CM1, CM3, CM3+, and CM4S) | GPIOs 0 and 1 (`i2c-10`) | GPIOs 28 and 29 (`i2c-0`)

Note | On the CM4IO and CM5IO, GPIOs 0 and 1 are also routed to pins 27 and 28 of the GPIO header.

To connect a camera to the CMIO or CMIO3, add the following directive to `/boot/firmware/config.txt` to accommodate the swapped pin assignment:

dtoverlay=cm-swap-i2c0

CM5 doesn’t need this overlay, because each CAM/DISP connector has its own I2C controller.

## compute-module:attach-a-camera-module-i2c-mapping-of-gpio-pins:003

Compute Module hardware > Attach a Camera Module > I2C mapping of GPIO pins

Custom carrier boards for CM1, CM3, CM3+, CM4S, CM4, and CM5 might use other pin assignments. Check the documentation for your board and use the following overrides depending on your layout:

Swap | Override
Use GPIOs 0 and 1 for `i2c0` | `i2c0-gpio0`

Swap | Override
Use GPIOs 28 and 29 for `i2c0` (default) | `i2c0-gpio28`

Swap | Override
Use GPIOs 44 and 45 for `i2c0` | `i2c0-gpio44`

Swap | Override
Use GPIOs 0 and 1 for `i2c10` (default) | `i2c10-gpio0`

Swap | Override
Use GPIOs 28 and 29 for `i2c10` | `i2c10-gpio28`

Swap | Override
Use GPIOs 44 and 45 for `i2c10` | `i2c10-gpio44`

## compute-module:attach-a-camera-module-i2c-mapping-of-gpio-pins-gpio-pins-for-shutdown:001

Compute Module hardware > Attach a Camera Module > I2C mapping of GPIO pins > GPIO pins for shutdown

For camera shutdown, the device tree uses the pins assigned by the `cam1_reg` and `cam0_reg` overlays.

The CM4IO provides a single GPIO pin for both aliases, so both cameras share the same regulator.

On the CM5IO, GPIO 34 controls the CAM/DISP0 regulator. The CAM/DISP1 regulator is always on, because its GPIO pin is permanently tied high.

The CMIO and CMIO3 have no GPIO pins dedicated to the camera regulators, or to any other function. The wiring in the previous procedures uses GPIO 3 for `cam1_reg` and GPIO 31 for `cam0_reg`. When you enable the regulators, you can’t use those GPIO pins for anything else. Because GPIO 3 is also used for `i2c-1`, the regulators are disabled by default. To enable them, add the following directives to `/boot/firmware/config.txt`:

`dtparam=cam1_reg`

`dtparam=cam0_reg`

## compute-module:attach-a-camera-module-i2c-mapping-of-gpio-pins-gpio-pins-for-shutdown:002

Compute Module hardware > Attach a Camera Module > I2C mapping of GPIO pins > GPIO pins for shutdown

To assign `cam1_reg` and `cam0_reg` to a specific pin on a custom board, use the following directives in `/boot/firmware/config.txt`:

`dtparam=cam1_reg_gpio=<pin number>`

`dtparam=cam0_reg_gpio=<pin number>`

For example, to use pin 42 as the regulator for CAM1, add the directive `dtparam=cam1_reg_gpio=42` to `/boot/firmware/config.txt`.

These directives work for GPIO pins connected directly to the system on chip (SoC), not for expander GPIO pins.

