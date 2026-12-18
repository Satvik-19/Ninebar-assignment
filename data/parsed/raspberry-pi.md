# Raspberry Pi computer hardware

## raspberry-pi:40-pin-gpio-header:001

Raspberry Pi computer hardware > 40-pin GPIO header

All current classic single-board computers (SBCs), Zero models, and keyboard computers include a 40-pin general-purpose input/output (GPIO) header, distributed across two rows of 20 pins, with standard 2.54 mm pin pitch. On some Zero models, the GPIO header doesn’t come with pins attached. For more information about these variants, see Zero models.

Note | Earlier models of classic Raspberry Pi SBCs that are no longer in production had a 26-pin GPIO header.

The GPIO header is the primary hardware bridge between your Raspberry Pi’s processor and external electronic components. Programs running on your Raspberry Pi use these pins to perform two core actions:

Receive input. Read digital states from connected sensors, switches, and buttons.

Send output. Transmit electrical signals to control external hardware like LEDs, motors, and displays.

## raspberry-pi:40-pin-gpio-header-pin-layout:001

Raspberry Pi computer hardware > 40-pin GPIO header > Pin layout

The 40-pin GPIO header is located along the top edge of standard circuit boards (classic SBCs and Zero models) and on the rear of keyboard-integrated models (keyboard computers).

The following figure shows the standard Raspberry Pi pin layout for Raspberry Pi B+ and later, and for all Zero models. On classic SBCs and Zero models, Pin 1 is located in the lower-left corner of the header; pin 40 is located at the diagonally opposite, upper-right corner of the header.

The GPIO header on keyboard computers has an inverted orientation; the header is rotated 180 degrees compared to a standard board layout, but pins 1 and 40 are labelled to help reduce confusion.

Warning | When connecting external hardware to the GPIO header, check the orientation and alignment of the GPIO header before applying power. Incorrect wiring can result in circuit failure, erratic behaviour, permanent thermal or overcurrent damage to connected peripherals, and irreversible electrical damage to your Raspberry Pi device’s SoC.

## raspberry-pi:40-pin-gpio-header-pin-layout-gpio-pin-labels-and-positions:001

Raspberry Pi computer hardware > 40-pin GPIO header > Pin layout > GPIO pin labels and positions

Physical pin numbers (1 to 40) don’t match the logical GPIO identifiers used in code. For example, `GP17` is physically located at pin 11 on a Raspberry Pi board.

The pin labels in the following figure correspond to the logical GPIO identifiers used in code rather than their sequential physical position on the board. This means that the GPIO pin numbering scheme, represented in yellow, isn’t in numerical order.

## raspberry-pi:40-pin-gpio-header-pin-layout-gpio-pinout-map:001

Raspberry Pi computer hardware > 40-pin GPIO header > Pin layout > GPIO pinout map

Raspberry Pi OS includes the GPIO Zero Python library, which allows you to display a map of the GPIO pins on your Raspberry Pi from the Terminal with the following command:

$ pinout

This command displays a pinout map showing the physical pin positions, logical GPIO identifiers, and pin functions.

## raspberry-pi:40-pin-gpio-header-pin-types:001

Raspberry Pi computer hardware > 40-pin GPIO header > Pin types

Each pin is mapped to a specific function categorised into four primary types, summarised in the following table.

Pin type | Quantity | Labelling | Voltage | Primary purpose
Power | 4 | `3V3` (2) `5V` (2) | 3.3 V DC 5.0 V DC | Provide power to compatible, low-current peripherals

Pin type | Quantity | Labelling | Voltage | Primary purpose
Ground | 8 | `GND` | 0 V | Provide a ground connection (0 volts), used to complete electrical circuits across the header.

Pin type | Quantity | Labelling | Voltage | Primary purpose
GPIO | 26 | `GPXX`, where `XX` is a number from 2 to 27 (`GP2` to `GP27`) | 3.3 V logic | General-purpose digital input and output pins, customisable through software; supports communication protocols (SPI, I2C, UART, PWM, and PCM).

## raspberry-pi:40-pin-gpio-header-pin-types:002

Raspberry Pi computer hardware > 40-pin GPIO header > Pin types

Pin type | Quantity | Labelling | Voltage | Primary purpose
ID EEPROM | 2 | `GP0` and `GP1` | 3.3 V logic | Reserved for use with Hardware Attached on Top (HAT) boards.

Note | GPIO pins 0 and 1, sometimes named `GPIO 0 (ID_SD)` and `GPIO 1 (ID_SC)`, respectively, are reserved for special-purpose use. Physically, these pins correspond with pins 27 and 28 on a Raspberry Pi board.

## raspberry-pi:40-pin-gpio-header-gpio-pin-inputs-outputs-and-communication-protocols:001

Raspberry Pi computer hardware > 40-pin GPIO header > GPIO pin inputs, outputs, and communication protocols

GPIO pins can operate in two modes: inputs and outputs. Some GPIO pins can also control connected components using specific communication protocols, including SPI, I2C, UART, PWM, and PCM.

## raspberry-pi:40-pin-gpio-header-gpio-pin-inputs-outputs-and-communication-protocols-inputs:001

Raspberry Pi computer hardware > 40-pin GPIO header > GPIO pin inputs, outputs, and communication protocols > Inputs

A GPIO pin designated as an input is read as high when connected to 3.3 V, and low when connected to 0 V. Internal pull-up or pull-down resistors help establish a defined input state when no external signal is being applied.

Warning | Raspberry Pi GPIO pins operate at 3.3 V and aren’t 5 V tolerant. Only the 5 V power pins are designed to supply 5 V power. Never apply 5 V directly to a GPIO pin because this can cause permanent damage to your Raspberry Pi’s SoC.

`GP2` (SDA) and `GP3` (SCL) have fixed 1.8 kΩ resistors. You can control pull-up or pull-down configuration for other pins through software.

## raspberry-pi:40-pin-gpio-header-gpio-pin-inputs-outputs-and-communication-protocols-outputs:001

Raspberry Pi computer hardware > 40-pin GPIO header > GPIO pin inputs, outputs, and communication protocols > Outputs

A GPIO pin designated as an output can be set to high (3.3 V) or low (0 V) to control connected electronic components.

An individual GPIO pin can supply up to 16 mA to an attached device, and all GPIO pins combined can supply a maximum total current of 50 mA.

Warning | While connecting simple components to GPIO pins is generally safe when wired correctly, take care when connecting electronic components to your Raspberry Pi. For LEDs, use a suitable current-limiting resistor. For motors, use a suitable motor driver, such as an H-bridge or motor controller board; never connect motors directly to GPIO pins.

## raspberry-pi:40-pin-gpio-header-gpio-pin-inputs-outputs-and-communication-protocols-communication-protocols-alternative-functions:001

Raspberry Pi computer hardware > 40-pin GPIO header > GPIO pin inputs, outputs, and communication protocols > Communication protocols (alternative functions)

Some GPIO pins can control connected components using specific communication protocols, including the following:

SPI (Serial Peripheral Interface), used to communicate with external SPI devices, such as sensors, displays, and other peripherals.

UART (Universal Asynchronous Receiver/Transmitter), used to send and receive serial data with devices such as microcontrollers.

PWM (Pulse Width Modulation), used to control the amount of power delivered to devices such as motors and LEDs.

PCM (Pulse Code Modulation), used for digital audio input and output.

I2C (Inter-Integrated Circuit), used to communicate with external I2C devices, such as sensors, displays, and other peripherals.

## raspberry-pi:40-pin-gpio-header-pin-functions:001

Raspberry Pi computer hardware > 40-pin GPIO header > Pin functions

The following table summarises the typical functions of each of the pins. Some functions are available on all pins; other functions are available on specific pins.

Most of the GPIO pins in this table have multiple alternative functions. GPIO pins with alternative functions allow peripheral hardware within the SoC to connect to selected GPIO pins instead of using them as general-purpose inputs or outputs. For example, I2C signals can be assigned to different supported GPIO pin locations.

For more detailed information about the functions available on the Raspberry Pi 5 family of devices, see Alternative function assignments in the Compute Module 5 datasheet.

For more detailed information about the functions available on the Raspberry Pi 4 family of devices, see Alternative function assignments in the Compute Module 4 datasheet.

For more detailed information about the functions available on earlier Raspberry Pi families of devices and Raspberry Pi Zero models, see Alternative Function Assignments in the BCM2835 peripherals datasheet.

Note | Pad control settings, such as output drive strength and Schmitt-trigger filtering, still apply when a pin is configured for an alternative function.

## raspberry-pi:40-pin-gpio-header-pin-functions:002

Raspberry Pi computer hardware > 40-pin GPIO header > Pin functions

Pin | Name | Type | Typical function
1 | `3V3` | Power | Transmits power as output to attached peripherals at 3.3 V

Pin | Name | Type | Typical function
2 | `5V` | Power | Provides 5 V power output to peripherals, or accepts 5 V power input to power a Raspberry Pi (for example, through a PoE+ HAT or third-party HAT)

Pin | Name | Type | Typical function
3 | `GP2` | GPIO | Serial Data Line (SDA); transmits data to and from an I2C device; this pin has a 1.8 kΩ on-board pull-up resistor to 3.3 V

Pin | Name | Type | Typical function
4 | `5V` | Power | Provides 5 V power output to peripherals, or accepts 5 V power input to power a Raspberry Pi (for example, through a PoE+ HAT or third-party HAT)

## raspberry-pi:40-pin-gpio-header-pin-functions:003

Raspberry Pi computer hardware > 40-pin GPIO header > Pin functions

Pin | Name | Type | Typical function
5 | `GP3` | GPIO | Serial Clock Line (SCL); provides a clock signal that synchronises communication between your Raspberry Pi and an I2C device; this pin has a 1.8 kΩ on-board pull-up resistor to 3.3 V

Pin | Name | Type | Typical function
6 | `GND` | Ground | Completes an electrical circuit connected to power

Pin | Name | Type | Typical function
7 | `GP4` | GPIO | `GPCLK0`; clock output

Pin | Name | Type | Typical function
8 | `GP14` | GPIO | Transmit Data (TXD); sends serial (UART) data to a connected device

Pin | Name | Type | Typical function
9 | `GND` | Ground | Completes an electrical circuit connected to power

Pin | Name | Type | Typical function
10 | `GP15` | GPIO | Receive Data (RXD); receives serial (UART) data from a connected device

Pin | Name | Type | Typical function
11 | `GP17` | GPIO | SPI chip enable (`CE1`)

## raspberry-pi:40-pin-gpio-header-pin-functions:004

Raspberry Pi computer hardware > 40-pin GPIO header > Pin functions

Pin | Name | Type | Typical function
12 | `GP18` | GPIO | PCM clock or SPI chip enable (CE0)

Pin | Name | Type | Typical function
13 | `GP27` | GPIO | 

Pin | Name | Type | Typical function
14 | `GND` | Ground | Completes an electrical circuit connected to power

Pin | Name | Type | Typical function
15 | `GP22` | GPIO | 

Pin | Name | Type | Typical function
16 | `GP23` | GPIO | 

Pin | Name | Type | Typical function
17 | `3V3` | Power | Transmits power as output to attached peripherals at 3.3 V

Pin | Name | Type | Typical function
18 | `GP24` | GPIO | 

Pin | Name | Type | Typical function
19 | `GP10` | GPIO | MOSI; sends data from your Raspberry Pi to a SPI device

Pin | Name | Type | Typical function
20 | `GND` | Ground | Completes an electrical circuit connected to power

Pin | Name | Type | Typical function
21 | `GP9` | GPIO | MISO; receives data from a SPI device

## raspberry-pi:40-pin-gpio-header-pin-functions:005

Raspberry Pi computer hardware > 40-pin GPIO header > Pin functions

Pin | Name | Type | Typical function
22 | `GP25` | GPIO | 

Pin | Name | Type | Typical function
23 | `GP11` | GPIO | Serial clock (`SCLK`); provides a clock signal for SPI

Pin | Name | Type | Typical function
24 | `GP8` | GPIO | SPI chip enable (`CE0`)

Pin | Name | Type | Typical function
25 | `GND` | Ground | Completes an electrical circuit connected to power

Pin | Name | Type | Typical function
26 | `GP7` | GPIO | SPI chip enable (`CE1`)

Pin | Name | Type | Typical function
27 | `GP0` | GPIO | I2C (`ID_SD`); used to identify a HAT

Pin | Name | Type | Typical function
28 | `GP1` | GPIO | I2C (`ID_SC`); used to identify a HAT

Pin | Name | Type | Typical function
29 | `GP5` | GPIO | 

Pin | Name | Type | Typical function
30 | `GND` | Ground | Completes an electrical circuit connected to power

## raspberry-pi:40-pin-gpio-header-pin-functions:006

Raspberry Pi computer hardware > 40-pin GPIO header > Pin functions

Pin | Name | Type | Typical function
31 | `GP6` | GPIO | 

Pin | Name | Type | Typical function
32 | `GP12` | GPIO | Pulse Width Modulation (`PWM0`) output

Pin | Name | Type | Typical function
33 | `GP13` | GPIO | Pulse Width Modulation (`PWM1`) output

Pin | Name | Type | Typical function
34 | `GND` | Ground | Completes an electrical circuit connected to power

Pin | Name | Type | Typical function
35 | `GP19` | GPIO | PCM frame sync (`PCM_FS`) or MISO (receives data from a SPI device)

Pin | Name | Type | Typical function
36 | `GP16` | GPIO | SPI chip enable (`CE2`)

Pin | Name | Type | Typical function
37 | `GP26` | GPIO | 

Pin | Name | Type | Typical function
38 | `GP20` | GPIO | PCM (`PCM_DIN`); audio data in

Pin | Name | Type | Typical function
39 | `GND` | Ground | Completes an electrical circuit connected to power

## raspberry-pi:40-pin-gpio-header-pin-functions:007

Raspberry Pi computer hardware > 40-pin GPIO header > Pin functions

Pin | Name | Type | Typical function
40 | `GP21` | GPIO | PCM (`PCM_DOUT`); audio data out

## raspberry-pi:40-pin-gpio-header-gpio-configuration:001

Raspberry Pi computer hardware > 40-pin GPIO header > GPIO configuration

This section covers the underlying architecture and low-level configuration of the GPIO hardware.

## raspberry-pi:40-pin-gpio-header-gpio-configuration-gpio-permissions:001

Raspberry Pi computer hardware > 40-pin GPIO header > GPIO configuration > GPIO permissions

To access GPIO ports, a user must be a member of the appropriate `gpio` group. The primary user account in Raspberry Pi OS is a member of the `gpio` group by default. Other users must be added to this group manually using the following command, replacing `<username>` with the actual username of the user:

$ sudo usermod -a -G gpio <username>

## raspberry-pi:40-pin-gpio-header-gpio-configuration-gpio-pads:001

Raspberry Pi computer hardware > 40-pin GPIO header > GPIO configuration > GPIO pads

The external GPIO connections on the SoC are sometimes referred to as 'pads' in the BCM2835 peripherals datasheet. In semiconductor terminology, pads are the chip’s electrical connection points to the outside world.

The GPIO pads include configurable CMOS push-pull output drivers and input buffers. Register-based settings can control the following:

Internal pull-up and pull-down resistors (enable or disable).

Output drive strength.

Input Schmitt-trigger filtering.

## raspberry-pi:40-pin-gpio-header-gpio-configuration-power-on-states:001

Raspberry Pi computer hardware > 40-pin GPIO header > GPIO configuration > Power-on states

Following a power-on reset, GPIO pins are generally configured as inputs. The default pull states are also applied, which are detailed in the Alternative Function Assignments table in the BCM2835 peripherals datasheet. Most GPIOs have a default pull applied.

## raspberry-pi:40-pin-gpio-header-gpio-configuration-interrupts:001

Raspberry Pi computer hardware > 40-pin GPIO header > GPIO configuration > Interrupts

Each GPIO pin configured as a general-purpose input can be configured as an interrupt source for the Arm processor. The following interrupt-generation modes are available:

Level-sensitive interrupts, initiated when the input signal is high or low. These interrupts maintain the interrupted state until the level has been cleared by system software, for example, by servicing the attached peripheral generating the interrupt.

Edge-sensitive interrupts, initiated with rising or falling signal transitions. Rising and falling edge detection has some synchronisation built into the detection. At the system clock frequency, the input is sampled, and an interrupt is generated when the transition meets the detection criteria within a three-cycle window. For example, `1, 0, 0` (high, low, low) and `0, 1, 1` (low, high, high) represent qualifying transitions.

Asynchronous edge detection, which bypasses the synchronisation involved in edge-sensitive interrupts, allowing the hardware to detect narrower input events.

## raspberry-pi:40-pin-gpio-header-voltage-specifications:001

Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications

There are two 5 V pins and two 3.3 V pins in the 40-pin GPIO header, as well as a number of ground (`GND`) pins. These pins can’t be reconfigured. The remaining pins are general-purpose 3.3 V pins, high outputs are set to 3.3 V and inputs are 3.3 V-tolerant.

## raspberry-pi:40-pin-gpio-header-voltage-specifications-bcm2835-bcm2836-bcm2837-and-rp3a0:001

Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications > BCM2835, BCM2836, BCM2837, and RP3A0

The following table gives the voltage specifications for the GPIO pins for BCM2835, BCM2836, BCM2837, and RP3A0 products (for example, Raspberry Pi Zero or Raspberry Pi 3B+). For information about Compute Modules, see the relevant Compute Module datasheets.

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
VIL | Input low voltage | - | - | - | 0.9 | V

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
VIH | Input high voltagea | - | 1.6 | - | - | V

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IIL | Input leakage current | TA = +85◦C | - | - | 5 | µA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
CIN | Input capacitance | - | - | 5 | - | pF

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
VOL | Output low voltageb | IOL = -2 mA | - | - | 0.14 | V

## raspberry-pi:40-pin-gpio-header-voltage-specifications-bcm2835-bcm2836-bcm2837-and-rp3a0:002

Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications > BCM2835, BCM2836, BCM2837, and RP3A0

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
VOH | Output high voltageb | IOH = 2 mA | 3.0 | - | - | V

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOL | Output low currentc | VO = 0.4 V | 18 | - | - | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOH | Output high currentc | VO = 2.3 V | 17 | - | - | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
RPU | Pullup resistor | - | 50 | - | 65 | kΩ

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
RPD | Pulldown resistor | - | 50 | - | 65 | kΩ

a Hysteresis enabled b Default drive strength (8 mA) c Maximum drive strength (16 mA)

## raspberry-pi:40-pin-gpio-header-voltage-specifications-bcm2711-products:001

Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications > BCM2711 products

The following table gives the voltage specifications for the GPIO pins on BCM2711 products (Raspberry Pi 4 and 400). For information about Compute Module 4, see the relevant Compute Module datasheet.

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
VIL | Input low voltage | - | - | - | 0.8 | V

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
VIH | Input high voltagea | - | 2.0 | - | - | V

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IIL | Input leakage current | TA = +85◦C | - | - | 10 | µA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
VOL | Output low voltageb | IOL = -4 mA | - | - | 0.4 | V

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
VOH | Output high voltageb | IOH = 4 mA | 2.6 | - | - | V

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOL | Output low currentc | VO = 0.4 V | 7 | - | - | mA

## raspberry-pi:40-pin-gpio-header-voltage-specifications-bcm2711-products:002

Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications > BCM2711 products

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOH | Output high currentc | VO = 2.6 V | 7 | - | - | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
RPU | Pullup resistor | - | 33 | - | 73 | kΩ

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
RPD | Pulldown resistor | - | 33 | - | 73 | kΩ

a Hysteresis enabled b Default drive strength (4 mA) c Maximum drive strength (8 mA)

## raspberry-pi:40-pin-gpio-header-voltage-specifications-rp1-products:001

Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications > RP1 products

The following table gives the voltage specifications for the GPIO pins on RP1-based products (Raspberry Pi 5, 500, and 500+). For information about Compute Module 5, see the relevant Compute Module datasheet.

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
VIL | Input low voltage | - | 0 | - | 0.8 | V

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
VIH | Input high voltage | - | 2.0 | - | 3.3 | V

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IIL | Input leakage current | - | - | - | 3 | µA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
VOL | Output low voltage | - | - | - | 0.4 | V

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
VOH | Output high voltage | - | 2.9 | - | - | V

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOL | Output current | Drive strength = 2 mA | 6.1 | 9.6 | 13.5 | mA

## raspberry-pi:40-pin-gpio-header-voltage-specifications-rp1-products:002

Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications > RP1 products

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOL | Output current | Drive strength = 4 mA | 9.2 | 14.3 | 20.2 | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOL | Output current | Drive strength = 8 mA | 15.3 | 23.9 | 33.7 | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOL | Output current | Drive strength = 12 mA | 18.4 | 28.7 | 40.5 | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOH | Output current | Drive strength = 2 mA | 4.5 | 6.3 | 8.4 | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOH | Output current | Drive strength = 4 mA | 6.8 | 9.5 | 12.6 | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOH | Output current | Drive strength = 8 mA | 11.4 | 15.8 | 21 | mA

## raspberry-pi:40-pin-gpio-header-voltage-specifications-rp1-products:003

Raspberry Pi computer hardware > 40-pin GPIO header > Voltage specifications > RP1 products

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
IOH | Output current | Drive strength = 12 mA | 13.6 | 19 | 25.2 | mA

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
RPU | Pull-up resistor | - | 37 | 55 | 86 | kΩ

Symbol | Parameter | Conditions | Min | Typical | Max | Unit
RPD | Pulldown resistor | - | 35 | 55 | 98 | kΩ

## raspberry-pi:raspberry-pi-boot-eeprom:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM

The following Raspberry Pi models use an EEPROM to boot the system:

Flagship models since Raspberry Pi 4B

Compute Module models since CM4 (including CM4S)

Keyboard models since Raspberry Pi 400

All other models of Raspberry Pi computer use the `bootcode.bin` file located in the boot filesystem.

Note | You can find the scripts and pre-compiled binaries used to create `rpi-eeprom` in the rpi-eeprom GitHub repository.

## raspberry-pi:raspberry-pi-boot-eeprom-reset-the-raspberry-pi-bootloader:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Reset the Raspberry Pi bootloader

This section provides instructions for reflashing the bootloader to reset it. You typically do this to recover a system that fails to boot, or to reset the bootloader configuration.

If, instead of resetting the bootloader, you want to upgrade the bootloader version or choose a different boot order, see Update the bootloader in the Configuration page.

The following instructions are relevant only to newer Raspberry Pi models that store the bootloader in an on-board SPI flash EEPROM:

Flagship single-board computers (SBCs) since Raspberry Pi 4B.

Compute Modules since CM4 (including CM4S).

All keyboard computers (Raspberry Pi 400, 500, and 500+).

On other Raspberry Pi models the boot ROM always loads the `bootcode.bin` file located in the boot partition of your boot media.

## raspberry-pi:raspberry-pi-boot-eeprom-reset-the-raspberry-pi-bootloader-diagnose-bootloader-issues:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Reset the Raspberry Pi bootloader > Diagnose bootloader issues

If your Raspberry Pi device fails to boot, the bootloader provides feedback in the following ways:

LED activity. The green LED on your Raspberry Pi can flash in specific patterns to indicate specific errors. Check the LED warning flash codes to identify errors based on the flash pattern. For example, seven short flashes of the green LED means that the kernel image wasn’t found.

HDMI diagnostic screen. On newer devices, the bootloader can display a diagnostic screen over HDMI during startup. If you have a monitor connected to your Raspberry Pi, this screen provides information like the bootloader version and build date, the detected boot order, and specific error codes if the OS fails to load. For more information, see Boot diagnostics.

## raspberry-pi:raspberry-pi-boot-eeprom-reset-the-raspberry-pi-bootloader-reflash-the-bootloader:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Reset the Raspberry Pi bootloader > Reflash the bootloader

Reflash the bootloader if your system fails to boot or if you want to reset the bootloader configuration. Reflashing the bootloader clears any local bootloader configuration that might be preventing your Raspberry Pi from booting.

Note | You can also reflash the bootloader using USB `rpiboot`. This method is typically used to mass provision Compute Modules. Reflashing the bootloader over USB is also the only option available for CM4 and CM4S. For more information, see Compute Module hardware.

To reflash the bootloader on your Raspberry Pi device:

Connect a spare or empty microSD storage device to your host computer.

Find and open Raspberry Pi Imager on your host computer.

In the Device tab, select your Raspberry Pi model from the list, and then select Next.

In the OS tab, scroll down to the bottom of the list and select Misc utility images > Bootloader > SD Card Boot, then select Next.

In the Storage tab, select your storage device and then select Next.

In the Writing tab, select Write.

## raspberry-pi:raspberry-pi-boot-eeprom-reset-the-raspberry-pi-bootloader-reflash-the-bootloader:002

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Reset the Raspberry Pi bootloader > Reflash the bootloader

Select I understand, erase and write; wait for the write to complete and then select Finish.

Eject the storage device from your host computer and then plug it into your Raspberry Pi.

Boot your Raspberry Pi by plugging it into power.

When the green activity LED flashes with a steady pattern and after your HDMI display shows a green screen, turn off your Raspberry Pi by disconnecting it from power and eject the boot media.

## raspberry-pi:raspberry-pi-boot-eeprom-update-the-bootloader-configuration:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Update the bootloader configuration

The `default` version of the bootloader represents the latest factory default firmware image. It updates to provide critical bug fixes, hardware support and periodically after features have been tested in the `latest` release. The `latest` bootloader updates more often to include the latest fixes and improvements.

Advanced users can switch to the `latest` bootloader to get the latest functionality.

First, ensure that your Raspberry Pi runs the latest software. Run the following command to update:

$ sudo apt update && sudo apt full-upgrade

Next, run the following command to open `raspi-config`:

$ sudo raspi-config

Navigate to `Advanced Options` > `Bootloader Version`. Select `Latest`, then choose `Yes` to confirm. Select `Finish` and confirm that you want to reboot.

If you run `sudo rpi-eeprom-update`, you should see that a more recent version of the bootloader is available and it’s the `latest` release.

## raspberry-pi:raspberry-pi-boot-eeprom-update-the-bootloader-configuration:002

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Update the bootloader configuration

*** UPDATE AVAILABLE ***
BOOTLOADER: update available
   CURRENT: Thu 18 Jan 13:59:23 UTC 2024 (1705586363)
    LATEST: Mon 22 Jan 10:41:21 UTC 2024 (1705920081)
   RELEASE: latest (/lib/firmware/raspberrypi/bootloader-2711/latest)
            Use raspi-config to change the release.

  VL805_FW: Using bootloader EEPROM
     VL805: up to date
   CURRENT: 000138c0
    LATEST: 000138c0

Now you can update your bootloader.

$ sudo rpi-eeprom-update -a
$ sudo reboot

Reboot, then run `sudo rpi-eeprom-update`. You should now see that the `CURRENT` date has updated to the latest version of the bootloader:

## raspberry-pi:raspberry-pi-boot-eeprom-update-the-bootloader-configuration:003

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Update the bootloader configuration

BOOTLOADER: up to date
   CURRENT: Mon 22 Jan 10:41:21 UTC 2024 (1705920081)
    LATEST: Mon 22 Jan 10:41:21 UTC 2024 (1705920081)
   RELEASE: latest (/lib/firmware/raspberrypi/bootloader-2711/latest)
            Use raspi-config to change the release.

  VL805_FW: Using bootloader EEPROM
     VL805: up to date
   CURRENT: 000138c0
    LATEST: 000138c0

## raspberry-pi:raspberry-pi-boot-eeprom-update-the-bootloader-configuration-read-the-current-bootloader-configuration:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Update the bootloader configuration > Read the current bootloader configuration

To view the configuration used by the current running bootloader, run the following command:

$ rpi-eeprom-config

## raspberry-pi:raspberry-pi-boot-eeprom-update-the-bootloader-configuration-read-the-configuration-from-an-bootloader-image:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Update the bootloader configuration > Read the configuration from an bootloader image

To read the configuration from a bootloader image:

$ rpi-eeprom-config pieeprom.bin

## raspberry-pi:raspberry-pi-boot-eeprom-update-the-bootloader-configuration-editing-the-current-bootloader-configuration:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Update the bootloader configuration > Editing the current bootloader configuration

The following command loads the current bootloader configuration into a text editor. When the editor is closed, `rpi-eeprom-config` applies the updated configuration to latest available bootloader release and uses `rpi-eeprom-update` to schedule an update when the system is rebooted:

$ sudo rpi-eeprom-config --edit
$ sudo reboot

If the updated configuration is identical or empty, then no changes are made.

## raspberry-pi:raspberry-pi-boot-eeprom-update-the-bootloader-configuration-applying-a-saved-configuration:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Update the bootloader configuration > Applying a saved configuration

The following command applies `boot.conf` to the latest available bootloader image and uses `rpi-eeprom-update` to schedule an update when the system is rebooted.

$ sudo rpi-eeprom-config --apply boot.conf
$ sudo reboot

## raspberry-pi:raspberry-pi-boot-eeprom-automatic-updates:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Automatic updates

The `rpi-eeprom-update` `systemd` service runs at startup and applies an update if a new image is available, automatically migrating the current bootloader configuration.

To disable automatic updates:

$ sudo systemctl mask rpi-eeprom-update

To re-enable automatic updates:

$ sudo systemctl unmask rpi-eeprom-update

Note | If the FREEZE_VERSION bootloader config is set then the update service will skip any automatic updates. This removes the need to individually disable the update service if there are multiple operating systems installed, or when swapping SD cards.

## raspberry-pi:raspberry-pi-boot-eeprom-automatic-updates-rpi-eeprom-update:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Automatic updates > rpi-eeprom-update

Raspberry Pi OS uses the `rpi-eeprom-update` script to implement an automatic update service. The script can also be run interactively or wrapped to create a custom bootloader update service.

Reading the current bootloader version:

$ vcgencmd bootloader_version

Check if an update is available:

$ sudo rpi-eeprom-update

Install the update:

$ sudo rpi-eeprom-update -a
$ sudo reboot

Cancel the pending update:

$ sudo rpi-eeprom-update -r

Installing a specific bootloader image:

$ sudo rpi-eeprom-update -d -f pieeprom.bin

The `-d` flag instructs `rpi-eeprom-update` to use the configuration in the specified image file instead of automatically migrating the current configuration.

Display the built-in documentation:

$ rpi-eeprom-update -h

## raspberry-pi:raspberry-pi-boot-eeprom-automatic-updates-a-b-bootloader-updates:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Automatic updates > A/B bootloader updates

A/B EEPROM bootloader updates protect against a Raspberry Pi device being unable to boot after an interrupted update — this protects the device if power is removed from it mid-update.

A/B-capable firmware splits the EEPROM into two partitions, A and B. At any time, one partition is 'committed' and is the partition that the device boots from by default. Updates are written to the other partition, leaving the committed partition untouched until the new image has been written in full and checked.

It is compatible only with the Raspberry Pi 5, Raspberry Pi Compute Module 5, and Raspberry Pi 5 keyboard computer devices.

A/B-capable firmware also supports a `tryboot` rollback mechanism that can test a new partition before committing to it. For more information, see the `rpi-eeprom-ab` README.

For information about A/B update for Raspberry Pi OS, see A/B boot update.

## raspberry-pi:raspberry-pi-boot-eeprom-automatic-updates-a-b-bootloader-updates-enable-a-b-bootloader-updates:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Automatic updates > A/B bootloader updates > Enable A/B bootloader updates

Note | While A/B firmware updates are enabled, tools that write to EEPROM directly (such as `flashrom`) no longer work.

To enable or disable A/B firmware updates with `raspi-config`:

From the command line, run the following command to update your Raspberry Pi software to the latest version:

$ sudo apt update && sudo apt full-upgrade

From the command line, run the following command to open `raspi-config`:

$ sudo raspi-config

Navigate to `6 Advanced Options > A14 AB Firmware` and select `Enable` or `Disable`.

Select `Finish` and reboot when prompted.

From the command line, run the following command to perform the A/B update.

$ rpi-eeprom-update

## raspberry-pi:raspberry-pi-boot-eeprom-bootloader-release-status:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Bootloader release status

The firmware release status corresponds to a particular subdirectory of bootloader firmware images (`/lib/firmware/raspberrypi/bootloader/...`), and can be changed to select a different release stream.

`default` – Updated for new hardware support, critical bug fixes and periodic update for new features that have been tested through the `latest` release

`latest` – Updated when new features are available

Since the release status string is just a subdirectory name, it’s possible to create your own release streams, for example, a pinned release or custom network boot configuration.

## raspberry-pi:raspberry-pi-boot-eeprom-bootloader-release-status-changing-the-bootloader-release:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Bootloader release status > Changing the bootloader release

Note | You can change which release stream is to be used during an update by editing the `/etc/default/rpi-eeprom-update` file and changing the `FIRMWARE_RELEASE_STATUS` entry to the appropriate stream.

## raspberry-pi:raspberry-pi-boot-eeprom-bootloader-release-status-updating-the-bootloader-configuration-in-an-bootloader-image-file:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Bootloader release status > Updating the bootloader configuration in an bootloader image file

The following command replaces the bootloader configuration in `pieeprom.bin` with `boot.conf` and writes the new image to `new.bin`:

$ rpi-eeprom-config --config boot.conf --out new.bin pieeprom.bin

## raspberry-pi:raspberry-pi-boot-eeprom-bootloader-release-status-recovery-bin:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Bootloader release status > recovery.bin

At power on, the ROM found on BCM2711 and BCM2712 looks for a file called `recovery.bin` in the root directory of the boot partition on the SD card. If a valid `recovery.bin` is found then the ROM executes this instead of the contents of the EEPROM. This mechanism ensures that the bootloader flash image can always be reset to a valid image with factory default settings.

For more information, see EEPROM bootflow.

## raspberry-pi:raspberry-pi-boot-eeprom-bootloader-release-status-bootloader-update-files:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Bootloader release status > Bootloader update files

Filename | Purpose
`recovery.bin` | Bootloader recovery executable

Filename | Purpose
`pieeprom.upd` | Bootloader EEPROM image

Filename | Purpose
`pieeprom.bin` | Bootloader EEPROM image – same as `pieeprom.upd` but changes `recovery.bin` behaviour to not rename itself to `RECOVERY.000`.

Filename | Purpose
`pieeprom.sig` | The sha256 checksum (and optional timestamp) of bootloader image (`pieeprom.upd`/`pieeprom.bin`)

Filename | Purpose
`vl805.bin` | The VLI805 USB firmware EEPROM image – Raspberry Pi 4B revision 1.3 and earlier only.

Filename | Purpose
`vl805.sig` | The sha256 checksum of vl805.bin

## raspberry-pi:raspberry-pi-boot-eeprom-bootloader-release-status-bootloader-update-files:002

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Bootloader release status > Bootloader update files

If the bootloader update image is called `pieeprom.upd`, then `recovery.bin` is renamed to `recovery.000` after the update has completed, then the system is rebooted. Because `recovery.bin` is no longer present the ROM loads the newly updated bootloader from SPI flash and the OS is booted as normal.

If the bootloader update image is called `pieeprom.bin` then `recovery.bin` will stop after the update has completed. On success the HDMI output will be green and the green activity LED is flashed rapidly. If the update fails, the HDMI output will be red and an error code will be displayed by the activity LED.

The `.sig` files contain the hexadecimal sha256 checksum of the corresponding image file on the first line, optionally followed by the timestamp of the image (`ts: unixtime`) on the next line; additional fields might be added in the future.

## raspberry-pi:raspberry-pi-boot-eeprom-bootloader-release-status-bootloader-update-files:003

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Bootloader release status > Bootloader update files

The ROM found on BCM2711 and BCM2712 does not support loading `recovery.bin` from USB mass storage or TFTP. Instead, newer versions of the bootloader support a self-update mechanism where the bootloader is able to reflash the SPI flash itself. See `ENABLE_SELF_UPDATE` on the bootloader configuration page.

The temporary EEPROM update files are automatically deleted by the `rpi-eeprom-update` service at startup.

For more information about the `rpi-eeprom-update` configuration file see `rpi-eeprom-update -h`.

## raspberry-pi:raspberry-pi-boot-eeprom-bootloader-release-status-eeprom-write-protect:001

Raspberry Pi computer hardware > Raspberry Pi boot EEPROM > Bootloader release status > EEPROM write protect

Both the bootloader and VLI EEPROMs support hardware write protection. See the `eeprom_write_protect` option for more information about how to enable this when flashing the EEPROMs.

## raspberry-pi:network-booting:001

Raspberry Pi computer hardware > Network booting

This section describes how network booting works on Raspberry Pi 3B, 3B+ and 2B v1.2.

On Raspberry Pi 4 and 5, network booting is implemented in the second stage bootloader in the EEPROM. For more information, see Raspberry Pi bootloader configuration.

We also have a tutorial about setting up a network boot system.

Network booting works only for the wired adapter built into the above models of Raspberry Pi. Booting over wireless LAN is not supported, nor is booting from any other wired network device.

## raspberry-pi:network-booting-network-boot-flow:001

Raspberry Pi computer hardware > Network booting > Network boot flow

To network boot, the boot ROM does the following:

Initialise on-board Ethernet device (Microchip LAN9500 or LAN7500)

Send DHCP request (with Vendor Class identifier DHCP option 60 set to `PXEClient:Arch:00000:UNDI:002001`)

Receive DHCP reply

(optional) Receive DHCP proxy reply

ARP to tftpboot server

ARP reply includes tftpboot server ethernet address

TFTP RRQ `bootcode.bin`

File not found: Server replies with TFTP error response with textual error message

File exists: Server will reply with the first block (512 bytes) of data for the file with a block number in the header

Raspberry Pi replies with TFTP ACK packet containing the block number, and repeats until the last block which is not 512 bytes

TFTP RRQ `bootsig.bin`

This will normally result in an error `file not found`. This is to be expected, and TFTP boot servers should be able to handle it.

## raspberry-pi:network-booting-network-boot-flow:002

Raspberry Pi computer hardware > Network booting > Network boot flow

From this point the `bootcode.bin` code continues to load the system. The first file it will try to access is `<serial_number>/start.elf`. If this does not result in an error then any other files to be read will be prepended with the `serial_number`. This is useful because it enables you to create separate directories with separate `start.elf` / kernels for your Raspberry Pi devices.

To get the serial number for the device you can either try this boot mode and see what file is accessed using tcpdump / wireshark, or you can run a standard Raspberry Pi OS SD card and `cat /proc/cpuinfo`.

If you put all your files into the root of your TFTP directory then all following files will be accessed from there.

## raspberry-pi:network-booting-debugging-network-boot-mode:001

Raspberry Pi computer hardware > Network booting > Debugging network boot mode

The first thing to check is that the OTP bit is correctly programmed. To do this, you need to add `program_usb_boot_mode=1` to `config.txt` and reboot (with a standard SD card that boots correctly into Raspberry Pi OS). After you’ve done this, you can run:

$ vcgencmd otp_dump | grep 17:

If row 17 contains `3020000a` then the OTP is correctly programmed. You can now remove the SD card, plug in Ethernet, and then the Ethernet LEDs should light up around 5 seconds after the Raspberry Pi powers up.

To capture the Ethernet packets on the server, use tcpdump on the tftpboot server (or DHCP server if they are different). You will need to capture the packets there otherwise you will not be able to see packets that get sent directly because network switches are not hubs!

$ sudo tcpdump -i eth0 -w dump.pcap

This will write everything from eth0 to a file named `dump.pcap`. You can then post-process or upload the packets to cloudshark for communication.

## raspberry-pi:network-booting-debugging-network-boot-mode-dhcp-request-reply:001

Raspberry Pi computer hardware > Network booting > Debugging network boot mode > DHCP request / reply

As a minimum you should see a DHCP request and reply which looks like the following:

## raspberry-pi:network-booting-debugging-network-boot-mode-dhcp-request-reply:002

Raspberry Pi computer hardware > Network booting > Debugging network boot mode > DHCP request / reply

6:44:38.717115 IP (tos 0x0, ttl 128, id 0, offset 0, flags [none], proto UDP (17), length 348)
    0.0.0.0.68 > 255.255.255.255.67: [no cksum] BOOTP/DHCP, Request from b8:27:eb:28:f6:6d, length 320, xid 0x26f30339, Flags [none] (0x0000)
	  Client-Ethernet-Address b8:27:eb:28:f6:6d
	  Vendor-rfc1048 Extensions
	    Magic Cookie 0x63825363
	    DHCP-Message Option 53, length 1: Discover
	    Parameter-Request Option 55, length 12:
	      Vendor-Option, Vendor-Class, BF, Option 128
	      Option 129, Option 130, Option 131, Option 132
	      Option 133, Option 134, Option 135, TFTP
	    ARCH Option 93, length 2: 0
	    NDI Option 94, length 3: 1.2.1
	    GUID Option 97, length 17: 0.68.68.68.68.68.68.68.68.68.68.68.68.68.68.68.68
	    Vendor-Class Option 60, length 32: "PXEClient:Arch:00000:UNDI:002001"
	    END Option 255, length 0
16:44:41.224619 IP (tos 0x0, ttl 64, id 57713, offset 0, flags [none], proto UDP (17), length 372)
    192.168.1.1.67 > 192.168.1.139.68: [udp sum ok] BOOTP/DHCP, Reply, length 344, xid 0x26f30339, Flags [none] (0x0000)
	  Your-IP 192.168.1.139
	  Server-IP 192.168.1.1
	  Client-Ethernet-Address b8:27:eb:28:f6:6d
	  Vendor-rfc1048 Extensions
	    Magic Cookie 0x63825363
	    DHCP-Message Option 53, length 1: Offer
	    Server-ID Option 54, length 4: 192.168.1.1

## raspberry-pi:network-booting-debugging-network-boot-mode-dhcp-request-reply:003

Raspberry Pi computer hardware > Network booting > Debugging network boot mode > DHCP request / reply

	    Lease-Time Option 51, length 4: 43200
	    RN Option 58, length 4: 21600
	    RB Option 59, length 4: 37800
	    Subnet-Mask Option 1, length 4: 255.255.255.0
	    BR Option 28, length 4: 192.168.1.255
	    Vendor-Class Option 60, length 9: "PXEClient"
	    GUID Option 97, length 17: 0.68.68.68.68.68.68.68.68.68.68.68.68.68.68.68.68
	    Vendor-Option Option 43, length 32: 6.1.3.10.4.0.80.88.69.9.20.0.0.17.82.97.115.112.98.101.114.114.121.32.80.105.32.66.111.111.116.255
	    END Option 255, length 0

`Vendor-Option Option 43` contains the important part of the reply. This must contain the string "Raspberry Pi Boot". Due to a bug in the boot ROM, you might need to add three spaces to the end of the string.

## raspberry-pi:network-booting-debugging-network-boot-mode-tftp-file-read:001

Raspberry Pi computer hardware > Network booting > Debugging network boot mode > TFTP file read

When the Vendor Option is correctly specified, you’ll see a subsequent TFTP RRQ packet being sent. RRQs can be replied to by either the first block of data or an error saying file not found. In a couple of cases they even receive the first packet and then the transmission is aborted by the Raspberry Pi (this happens when checking whether a file exists). The example below is just three packets: the original read request, the first data block (which is always 516 bytes containing a header and 512 bytes of data, although the last block is always less than 512 bytes and can be zero length), and the third packet (the ACK which contains a frame number to match the frame number in the data block).

## raspberry-pi:network-booting-debugging-network-boot-mode-tftp-file-read:002

Raspberry Pi computer hardware > Network booting > Debugging network boot mode > TFTP file read

16:44:41.224964 IP (tos 0x0, ttl 128, id 0, offset 0, flags [none], proto UDP (17), length 49)
    192.168.1.139.49152 > 192.168.1.1.69: [no cksum]  21 RRQ "bootcode.bin" octet
16:44:41.227223 IP (tos 0x0, ttl 64, id 57714, offset 0, flags [none], proto UDP (17), length 544)
    192.168.1.1.55985 > 192.168.1.139.49152: [udp sum ok] UDP, length 516
16:44:41.227418 IP (tos 0x0, ttl 128, id 0, offset 0, flags [none], proto UDP (17), length 32)
    192.168.1.139.49152 > 192.168.1.1.55985: [no cksum] UDP, length 4

## raspberry-pi:network-booting-known-problems:001

Raspberry Pi computer hardware > Network booting > Known problems

There are a number of known problems with the Ethernet boot mode. Since the implementation of the boot modes is in the chip itself, there are no workarounds other than to use an SD card with just the `bootcode.bin` file.

## raspberry-pi:network-booting-known-problems-dhcp-requests-time-out-after-five-tries:001

Raspberry Pi computer hardware > Network booting > Known problems > DHCP requests time out after five tries

The Raspberry Pi will attempt a DHCP request five times with five seconds in between, for a total period of 25 seconds. If the server is not available to respond in this time, then the Raspberry Pi will drop into a low-power state. There is no workaround for this other than bootcode.bin on an SD card.

## raspberry-pi:network-booting-known-problems-tftp-server-on-separate-subnet-not-supported:001

Raspberry Pi computer hardware > Network booting > Known problems > TFTP server on separate subnet not supported

Fixed in Raspberry Pi 3 Model B+ (BCM2837B0).

## raspberry-pi:network-booting-known-problems-dhcp-relay-broken:001

Raspberry Pi computer hardware > Network booting > Known problems > DHCP relay broken

The DHCP check also checked if the hops value was `1`, which it wouldn’t be with DHCP relay.

Fixed in Raspberry Pi 3 Model B+.

## raspberry-pi:network-booting-known-problems-raspberry-pi-boot-string:001

Raspberry Pi computer hardware > Network booting > Known problems > Raspberry Pi boot string

The "Raspberry Pi Boot " string in the DHCP reply requires the extra three spaces due to an error calculating the string length.

Fixed in Raspberry Pi 3 Model B+.

## raspberry-pi:network-booting-known-problems-dhcp-uuid-constant:001

Raspberry Pi computer hardware > Network booting > Known problems > DHCP UUID constant

The DHCP UUID is set to be a constant value.

Fixed in Raspberry Pi 3 Model B+; the value is set to the 32-bit serial number.

## raspberry-pi:network-booting-known-problems-arp-check-can-fail-to-respond-in-the-middle-of-tftp-transaction:001

Raspberry Pi computer hardware > Network booting > Known problems > ARP check can fail to respond in the middle of TFTP transaction

The Raspberry Pi only responds to ARP requests when it’s in the initialisation phase; when it’s begun transferring data, it fails to continue responding.

Fixed in Raspberry Pi 3 Model B+.

## raspberry-pi:network-booting-known-problems-dhcp-request-reply-ack-sequence-not-correctly-implemented:001

Raspberry Pi computer hardware > Network booting > Known problems > DHCP request/reply/ack sequence not correctly implemented

At boot time, Raspberry Pi broadcasts a DHCPDISCOVER packet. The DHCP server replies with a DHCPOFFER packet. The Raspberry Pi then continues booting without doing a DHCPREQUEST or waiting for DHCPACK. This might result in two separate devices being offered the same IP address and using it without it being properly assigned to the client.

Different DHCP servers have different behaviours in this situation. dnsmasq (depending upon settings) will hash the MAC address to determine the IP address, and ping the IP address to make sure it isn’t already in use. This reduces the chances of this happening because it requires a collision in the hash.

## raspberry-pi:raspberry-pi-bootloader-configuration-edit-the-configuration:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Edit the configuration

Before editing the bootloader configuration, update your system to get the latest version of the `rpi-eeprom` package.

To view the current EEPROM configuration, run the following command:

$ rpi-eeprom-config

To edit the current EEPROM configuration and apply the updates to latest EEPROM release, run the following command:

$ sudo rpi-eeprom-config --edit

For more information about the EEPROM update process, see boot EEPROM.

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties

This section describes all the configuration items available in the bootloader. The syntax is the same as config.txt but the properties are specific to the bootloader. Conditional filters are also supported except for EDID.

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-uart:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > BOOT_UART

If `1` then enable firmware debug output on the primary UART (the UART pointed to by `/dev/serial0`).

On Raspberry Pi 5, this is `UART10` by default, which is exposed on the debug UART connector. However, in some configurations, Raspberry Pi 5 exposes the primary UART on GPIO 14 and 15 (`UART0`). On Raspberry Pi 4, the primary UART is exposed on GPIO 14 and 15. For more information, see Primary and secondary UART.

Configure the receiving debug terminal at 115200 bps, 8 data bits, 1 stop bit, no parity.

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-uart-baud:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > UART_BAUD

Flagship models since Raspberry Pi 5 only.

Changes the baud rate for the bootloader UART.

Supported values: `9600`, `19200`, `38400`, `57600`, `115200`, `230400`, `460800`, `921600`

Default: `115200`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-wake-on-gpio:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > WAKE_ON_GPIO

If `1` then `sudo halt` will run in a lower power mode until either GPIO3 or GLOBAL_EN are shorted to ground.

This setting is not relevant for Raspberry Pi 5 and later, Raspberry Pi Compute Module 5 and later, and Raspberry Pi 500 and later, because the dedicated power button can always be used to wake from `HALT` or `STANDBY`.

The default bootloader images for Raspberry Pi 4, Raspberry Pi 400, and Raspberry Pi Compute Module 4 set this value to `1` in the bootloader config. A bootloader config that doesn’t set `WAKE_ON_GPIO` uses `0`.

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-power-off-on-halt:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > POWER_OFF_ON_HALT

If `1` and `WAKE_ON_GPIO=0` then `sudo halt` will switch off all PMIC outputs. This is lowest possible power state for halt but might cause problems with some HATs because 5V will still be on. `GLOBAL_EN` must be shorted to ground to boot.

The dedicated power button on Raspberry Pi 400 operates even if the processor is switched off. This behaviour is enabled by default, however, `WAKE_ON_GPIO=2` can be set to use an external GPIO power button instead of the dedicated power button.

On Raspberry Pi 5 and later, and on Raspberry Pi 500 and later, this places the PMIC in `STANDBY` mode where all outputs are switched off. There is no need to set `WAKE_ON_GPIO` and pressing the dedicated power button boots the device.

Default: `1` on Compute Modules since CM5 and Keyboard models; otherwise `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-wait-for-power-button:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > WAIT_FOR_POWER_BUTTON

Flagship models since Raspberry Pi 5 only.

If this property and `POWER_OFF_ON_HALT` are both set to `1` then the bootloader will immediately power-off and wait for the power to be pressed on the first boot after the power supply has been removed. This means that instead of booting immediately after power-loss the system will wait for the power button to be pressed.

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-order:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > BOOT_ORDER

The `BOOT_ORDER` setting allows flexible configuration for the priority of different boot modes. It is represented as a 32-bit unsigned integer where each nibble represents a boot-mode. The boot modes are attempted in lowest significant nibble to highest significant nibble order.

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-order-boot-order-fields:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > BOOT_ORDER > BOOT_ORDER fields

The `BOOT_ORDER` property defines the sequence for the different boot modes. It is read right to left, and up to eight digits can be defined.

Value | Mode | Description
`0x0` | `SD CARD DETECT` | Try SD then wait for card-detect to indicate that the card has changed. Deprecated now that `0xf` (`RESTART`) is available.

Value | Mode | Description
`0x1` | `SD CARD` | SD card (or eMMC on Compute Module 4).

Value | Mode | Description
`0x2` | `NETWORK` | Network boot – See Network boot server tutorial.

Value | Mode | Description
`0x3` | `RPIBOOT` | RPIBOOT – See usbboot.

Value | Mode | Description
`0x4` | `USB-MSD` | USB mass storage boot – See USB mass storage boot.

Value | Mode | Description
`0x5` | `BCM-USB-MSD` | USB 2.0 boot from USB Type C socket (CM4: USB type A socket on CM4IO board). Not available on Raspberry Pi 5.

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-order-boot-order-fields:002

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > BOOT_ORDER > BOOT_ORDER fields

Value | Mode | Description
`0x6` | `NVME` | CM4, CM5, Raspberry Pi 5, and 500+ only: boot from an NVMe SSD connected to the PCIe interface. For more information, see NVMe boot.

Value | Mode | Description
`0x7` | `HTTP` | HTTP boot over ethernet. See HTTP boot for more details.

Value | Mode | Description
`0xe` | `STOP` | Stop and display error pattern. A power cycle is required to exit this state.

Value | Mode | Description
`0xf` | `RESTART` | Restart from the first boot-mode in the `BOOT_ORDER` field (loop).

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-order-boot-order-fields:003

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > BOOT_ORDER > BOOT_ORDER fields

`RPIBOOT` is normally enabled implicitly by selecting the `nRPIBOOT` jumper on a CM4 or CM5 IO board. However, it can be useful to set this within a custom `BOOT_ORDER` for development or provisioning, for example, by using `set_reboot_order`. If used, always set it as the last option in the `BOOT_ORDER` because this boot mode doesn’t support timeouts or retries.

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-order-boot-order-examples:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > BOOT_ORDER > BOOT_ORDER examples

BOOT_ORDER | Description
`0xf41` | Try SD first, followed by USB-MSD then repeat (default if `BOOT_ORDER` is empty)

BOOT_ORDER | Description
`0xf14` | Try USB first, followed by SD then repeat

BOOT_ORDER | Description
`0xf21` | Try SD first, followed by NETWORK then repeat

BOOT_ORDER | Description
`0xf46` | Try NVMe first, followed by USB-MSD then repeat

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-watchdog-timeout:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > BOOT_WATCHDOG_TIMEOUT

If set to a non-zero value (in seconds), enables a hardware watchdog timer in the bootloader. If the OS is not started within the specified time, the watchdog will reset the system.

The bootloader watchdog is automatically cancelled as soon as the Arm CPU is started. It does not monitor the OS after the handover from the bootloader.

This is useful for unattended or remote systems to ensure recovery from failed boots (for example, if the OS never loads).

Default: `0` (disabled)

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-watchdog-partition:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > BOOT_WATCHDOG_PARTITION

If the bootloader watchdog triggers, this property specifies the partition number to boot from after the reset. This allows for automatic failover to a recovery or alternate partition.

If not set, the bootloader will retry the default partition (0).

You can use this in conjunction with the expression filter to apply different settings or select a different boot flow when the watchdog triggers a reboot to a specific partition.

See also the PARTITION property for more information about how to use high partition numbers to detect a watchdog trigger.

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-max-restarts:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > MAX_RESTARTS

If the RESTART (`0xf`) boot-mode is encountered more than MAX_RESTARTS times then a watchdog reset is triggered. This isn’t recommended for general use but might be useful for test or remote systems where a full reset is needed to resolve issues with hardware or network interfaces.

Default: `-1` (infinite)

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-reboot-on-fatal-error:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > REBOOT_ON_FATAL_ERROR

If a fatal error is encountered during boot, the bootloader displays the error pattern on the activity LED three times and then performs a hard reset. This can mitigate intermittent hardware issues caused by power supplies, HATs, or board temperature. This setting only applies to the bootloader and has no effect after the OS has started.

Displaying the error pattern three times before resetting rate-limits reboots. If a faster reboot is required, use `BOOT_WATCHDOG_TIMEOUT` instead.

Set `REBOOT_ON_FATAL_ERROR=0` to disable automatic rebooting and instead display the error pattern indefinitely.

Default: `1`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-sd-boot-max-retries:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > SD_BOOT_MAX_RETRIES

The number of times that SD boot will be retried after failure before moving to the next boot-mode defined by `BOOT_ORDER`.

`-1` means infinite retries.

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-sd-overcurrent-check:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > SD_OVERCURRENT_CHECK

Raspberry Pi 4 Model B, Raspberry Pi 5, Raspberry Pi 500, and Raspberry Pi 500+ only.

Before booting, the bootloader checks the SD power switch overcurrent signal. The overcurrent signal occurs if the SD card is damaged and has a short circuit which will cause it to get hot.

If an over-current condition is detected, the bootloader switches off power to the SD card and waits five seconds before probing the SD card again. This error is displayed on the diagnostic screen, the UART and the activity LED (1 long, 2 short flashes).

The overcurrent check can be switched from an error to a non-blocking warning by setting `SD_OVERCURRENT_CHECK=0` in the bootloader config.

Default: `1`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-sd-quirks:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > SD_QUIRKS

The `SD_QUIRKS` property provides a set of options to support device bringup and workaround interoperability issues.

The flags are implemented as a bit-field. Undefined bits are reserved for future use and should be set to zero.

Value | Behaviour
`0x1` | Disable SD High Speed modes. The card clock is limited to 12.5 MHz

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-net-boot-max-retries:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > NET_BOOT_MAX_RETRIES

The number of times that network boot will be retried after failure before moving to the next boot-mode defined by `BOOT_ORDER`.

`-1` means infinite retries.

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-dhcp-timeout:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > DHCP_TIMEOUT

The timeout in milliseconds for the entire DHCP sequence before failing the current iteration.

Minimum: `5000`

Default: `45000`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-dhcp-req-timeout:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > DHCP_REQ_TIMEOUT

The timeout in milliseconds before retrying DHCP DISCOVER or DHCP REQ.

Minimum: `500`

Default: `4000`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-tftp-file-timeout:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > TFTP_FILE_TIMEOUT

The timeout in milliseconds for an individual file download through TFTP.

Minimum: `5000`

Default: `30000`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-tftp-ip:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > TFTP_IP

Optional dotted decimal ip address (for example, `192.168.1.99`) for the TFTP server which overrides the server-ip from the DHCP request.

This might be useful on home networks because tftpd-hpa can be used instead of dnsmasq where broadband router is the DHCP server.

Default: `""`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-tftp-prefix:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > TFTP_PREFIX

In order to support unique TFTP boot directories for each Raspberry Pi, the bootloader prefixes the filenames with a device-specific directory. If neither start4.elf nor start.elf are found in the prefixed directory then the prefix is cleared.

On earlier models the serial number is used as the prefix, however on Raspberry Pi 4 and 5 the MAC address is no longer generated from the serial number, making it difficult to automatically create tftpboot directories on the server by inspecting DHCPDISCOVER packets. To support this, you can customise the TFTP_PREFIX to either be the MAC address, a fixed value or the serial number (default).

Value | Description
0 | Use the serial number, for example, `9ffefdef/`

Value | Description
1 | Use the string specified by `TFTP_PREFIX_STR`

Value | Description
2 | Use the MAC address, for example, `dc-a6-32-01-36-c2/`

Default: 0

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-tftp-prefix-str:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > TFTP_PREFIX_STR

Specify the custom directory prefix string used when `TFTP_PREFIX` is set to 1. For example:- `TFTP_PREFIX_STR=tftp_test/`

Default: `""`

Max length: 32 characters

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-pxe-option43:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > PXE_OPTION43

Overrides the PXE Option43 match string with a different string. It’s normally better to apply customisations to the DHCP server than change the client behaviour, but this option is provided in case that’s not possible.

Default: `Raspberry Pi Boot`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-dhcp-option97:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > DHCP_OPTION97

In earlier releases the client GUID (Option97) was just the serial number repeated four times. By default, the new GUID format is the concatenation of the four-character code (FourCC) (`RPi4` `0x34695052` for Raspberry Pi 4 or `RPi5` `0x35695052` for Raspberry Pi 5), the board revision (for example, `0x00c03111` or `0x00d04170`) (4-bytes), the least significant 4 bytes of the mac address and the 4-byte serial number. This is intended to be unique but also provides structured information to the DHCP server, allowing Raspberry Pi 4 and 5 computers to be identified without relying upon the Ethernet MAC OUID.

Specify `DHCP_OPTION97=0` to revert the old behaviour or a non-zero hex-value to specify a custom 4-byte prefix.

Default: `0x34695052`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-mac-address:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > MAC_ADDRESS

Overrides the Raspberry Pi Ethernet MAC address with the given value, for example, `dc:a6:32:01:36:c2`

Default: `""`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-mac-address-otp:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > MAC_ADDRESS_OTP

Overrides the Raspberry Pi Ethernet MAC address with a value stored in the Customer OTP registers.

For example, to use a MAC address stored in rows 0 and 1 of the `Customer OTP`.

MAC_ADDRESS_OTP=0,1

The first value (row 0 in the example) contains the OUI and the most significant 8 bits of the MAC address. The second value (row 1 in the example) stores the remaining 16-bits of the MAC address. This is the same format as used for the Raspberry Pi MAC address programmed at manufacture.

Any two customer rows can be selected and combined in either order.

The `Customer OTP` rows are OTP registers 36 to 43 in the `vcgencmd otp_dump` output so if the first two rows are programmed as follows then `MAC_ADDRESS_OTP=0,1` would give a MAC address of `e4:5f:01:20:24:7e`.

36:247e0000
37:e45f0120

Default: `""`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-static-ip-address-configuration:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > Static IP address configuration

If TFTP_IP and the following options are set then DHCP is skipped and the static IP configuration is applied. If the TFTP server is on the same subnet as the client, `GATEWAY` can be omitted.

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-static-ip-address-configuration-client-ip:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > Static IP address configuration > CLIENT_IP

The IP address of the client, for example, `192.168.0.32`

Default: `""`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-static-ip-address-configuration-subnet:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > Static IP address configuration > SUBNET

The subnet address mask, for example, `255.255.255.0`

Default: `""`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-static-ip-address-configuration-gateway:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > Static IP address configuration > GATEWAY

The gateway address to use if the TFTP server is on a different subnet, for example, `192.168.0.1`

Default: `""`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-disable-hdmi:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > DISABLE_HDMI

The HDMI boot diagnostics display is disabled if `DISABLE_HDMI=1`. Other non-zero values are reserved for future use.

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-hdmi-delay:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > HDMI_DELAY

Skip rendering of the HDMI diagnostics display for up to N seconds (default 5) unless a fatal error occurs. The default behaviour is designed to avoid the bootloader diagnostics screen from briefly appearing during a normal SD/USB boot.

Default: `5`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-enable-self-update:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > ENABLE_SELF_UPDATE

Enables the bootloader to update itself from a TFTP or USB mass storage device (MSD) boot filesystem.

If self-update is enabled then the bootloader will look for the update files (.sig/.upd) in the boot file system. If the update image differs from the current image then the update is applied and system is reset. Otherwise, if the EEPROM images are byte-for-byte identical then boot continues as normal.

Notes:

Bootloader releases prior to 2021 do not support `self-update`.

Prior to 2022, self-update was not enabled in SD boot. On a Raspberry Pi 4, the ROM can already load recovery.bin from the SD card. On a CM4, neither self-update nor recovery.bin have any effect and USB boot is required (see the Compute Module EEPROM bootloader docs).

Starting in 2022 (beta and stable), self-update from an SD card is enabled.

For network boot make sure that the TFTP `boot` directory can be mounted through NFS and that `rpi-eeprom-update` can write to it.

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-enable-self-update:002

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > ENABLE_SELF_UPDATE

Default: `1`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-freeze-version:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > FREEZE_VERSION

Previously this property was only checked by the `rpi-eeprom-update` script. However, now that self-update is enabled the bootloader will also check this property. If set to 1, this overrides `ENABLE_SELF_UPDATE` to stop automatic updates. To disable `FREEZE_VERSION` you will have to use SD card boot with recovery.bin.

Custom EEPROM update scripts must also check this flag.

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-http-host:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > HTTP_HOST

If network install or HTTP boot is initiated, `boot.img` and `boot.sig` are downloaded from this server.

Invalid host names will be ignored. They should only contain lower case alphanumeric characters and `-` or `.`. If `HTTP_HOST` is set then HTTPS is disabled and plain HTTP used instead. You can specify an IP address to avoid the need for a DNS lookup. Don`t include the HTTP scheme or any forward slashes in the hostname.

Default: `fw-download-alias1.raspberrypi.com`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-http-port:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > HTTP_PORT

You can use this property to change the port used for network install and HTTP boot. HTTPS is enabled when using the default host `fw-download-alias1.raspberrypi.com`. If `HTTP_HOST` is changed then HTTPS is disabled and plain HTTP will be used instead.

When HTTPS is disabled, plain HTTP will still be used even if `HTTP_PORT` is changed to `443`.

Default: `443` if HTTPS is enabled otherwise `80`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-http-path:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > HTTP_PATH

The path used for network install and HTTP boot.

Case-sensitive. Use forward (Linux) slashes for the path separator. Leading and trailing forward slashes are not required.

If `HTTP_HOST` is not set, `HTTP_PATH` is ignored and the URL will be `https://fw-download-alias1.raspberrypi.com:443/net_install/boot.img`. If `HTTP_HOST` is set the URL will be `http://<HTTP_HOST>:<HTTP_PORT>/<HTTP_PATH>/boot.img`

Default: `net_install`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-http-cacert-hash:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > HTTP_CACERT_HASH

The SHA-256 hash (as a hex string) of a DER-encoded CA certificate to use for HTTPS network install and HTTP boot when `HTTP_HOST` is set to a custom server. The CA certificate itself is embedded in the EEPROM image using `rpi-eeprom-config --cacertder`.

When `HTTP_CACERT_HASH` is specified alongside `HTTP_HOST` and `HTTP_PATH`, network install and HTTP boot use HTTPS over port 443 instead of plain HTTP over port 80.

See HTTP boot for more details.

Default: `""` (not set)

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-imager-repo-url:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > IMAGER_REPO_URL

The Raspberry Pi Imager application is configured with a JSON file downloaded at startup. By default, Raspberry Pi Imager uses the JSON at https://downloads.raspberrypi.com/os_list_imagingutility_v4.json.

Note | Using `IMAGER_REPO_URL` to configure a network install with the embedded Raspberry Pi Imager isn’t currently supported because of a known issue.

You can also change the JSON file used by the Raspberry Pi Imager application on your computer so that it offers your own images. For instructions, see Use a custom image repository.

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-net-install-enabled:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > NET_INSTALL_ENABLED

When network install is enabled, the bootloader displays the network install screen on boot if it detects a keyboard.

To enable network install, add `NET_INSTALL_ENABLED=1`, or to disable network install add `NET_INSTALL_ENABLED=0`.

This setting is ignored and network install is disabled if `DISABLE_HDMI=1` is set.

In order to detect the keyboard, network install must initialise the USB controller and enumerate devices. This increases boot time by approximately 1 second so it might be advantageous to disable network install in some embedded applications.

Default: `1` on Flagship models since Raspberry Pi 4B and Keyboard models; `0` on Compute Modules since CM4 (including CM4S).

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-net-install-at-power-on:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > NET_INSTALL_AT_POWER_ON

When set to `1`, displays the network install UI briefly after a cold boot to make this feature more obvious to new users. Overrides `NET_INSTALL_ENABLED` if the settings conflict.

The default bootloader images set this value to `1` in the bootloader config. To disable the brief network install UI display, use the `Advanced Options` menu in `raspi-config` or manually delete this line in `rpi-eeprom-config`:

$ sudo rpi-eeprom-config --edit

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-net-install-keyboard-wait:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > NET_INSTALL_KEYBOARD_WAIT

If network install is enabled, the bootloader attempts to detect a keyboard and the `SHIFT` key to initiate network install. You can change the length of this wait in milliseconds with this property.

Setting this to `0` disables the keyboard wait, although network install can still be initiated if no boot files are found and USB boot-mode `4` is in `BOOT_ORDER`.

Note | Testing suggests keyboard and SHIFT detection takes at least 750ms.

Default: `900`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-netconsole-advanced-logging:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > NETCONSOLE – advanced logging

`NETCONSOLE` duplicates debug messages to the network interface. The IP addresses and ports are defined by the `NETCONSOLE` string.

Note | NETCONSOLE blocks until the Ethernet link is established or a timeout occurs. The timeout value is `DHCP_TIMEOUT` although DHCP is not attempted unless network boot is requested.

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-netconsole-advanced-logging-format:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > NETCONSOLE – advanced logging > Format

For more information, see the Netconsole documentation.

src_port@src_ip/dev_name,dst_port@dst_ip/dst_mac
E.g. [email protected]/,6666@/

In order to simplify parsing, the bootloader requires every field separator to be present. You must specify the source IP address, but you can leave the following fields blank to use their default values:

`src_port` – `6665`

`dev_name` – `""` (the device name is always ignored)

`dst_port` – `6666`

`dst_ip` – `255.255.255.255`

`dst_mac` – `00:00:00:00:00`

One way to view the data is to connect the test Raspberry Pi 4 to another Raspberry Pi running WireShark and select `udp.srcport == 6665` as a filter and select Analyze → Follow → UDP stream to view as an ASCII log.

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-netconsole-advanced-logging-format:002

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > NETCONSOLE – advanced logging > Format

`NETCONSOLE` should not be enabled by default because it might cause network problems. It can be enabled on demand through a GPIO filter:

# Enable debug if GPIO 7 is pulled low
[gpio7=0]
NETCONSOLE=[email protected]/,6666@/

Default: `""` (not enabled)

Max length: 32 characters

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-partition:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > PARTITION

The `PARTITION` option can be used to specify the boot partition number, if it has not explicitly been set by the `reboot` command (for example, `sudo reboot N`) or by `boot_partition=N` in `autoboot.txt`. This could be used to boot from a rescue partition if the user presses a button.

The latest firmware also allows high partition numbers (> 31) to be overridden. This allows a custom setup of the system hardware watchdog to trigger a reboot with a special high partition number (for example, 62) which can be detected by the bootloader (using a conditional filter) and remapped to a recovery partition.

Example:

# System watchdog fired - boot the rescue partition with additional options
# Disable SD high speed mode and enable HDMI diagnostics immediately.
[partition=62]
PARTITION=2
HDMI_DELAY=0
SD_QUIRKS=1

# Boot from partition 2 if GPIO 7 is pulled low
[gpio7=0]
PARTITION=2

Default: 0

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-partition-walk:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > PARTITION_WALK

This property is designed to improve the reliability of `A/B` boot schemes using `autoboot.txt` by searching for bootable partitions if the specified partition does not appear to be bootable. If `PARTITION_WALK=1` and the requested partition is not bootable and does not have a valid `autoboot.txt` then the bootloader will check each partition in turn (up to 8 and wrapping to 0) to see if it is bootable (contains `start4.elf` on a Raspberry Pi 4, or `config.txt` and a suitable device-tree on Raspberry Pi 5 or later).

During the "partition walk" `autoboot.txt` files are not processed to avoid cycling dependencies. It is assumed that the requested boot partition has failed and the system is attempting recovery.

Default: `1`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-bootvar0:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > BOOTVAR0

Allows setting the conditional variable `bootvar0` used by `config.txt`. See bootvar0.

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-pcie-probe:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > PCIE_PROBE

Flagship models since Raspberry Pi 5 only.

If set to `1`, the bootloader enumerates the PCIe x1 interface to discover NVMe devices during boot. This is required for custom PCIe expansion designs that don’t support the HAT+ specification. HAT+ compliant devices are auto-detected and don’t require this setting.

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-psu-max-current:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > PSU_MAX_CURRENT

Raspberry Pi 5 only.

If set, this property instructions the firmware to skip USB power-delivery negotiation and assume that it is connected to a power supply with the given current rating. Typically, this is either set to `3000` or `5000` for either a low- or high-current capable power supply.

Default: `""`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-usb-msd-exclude-vid-pid:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > USB_MSD_EXCLUDE_VID_PID

A list of up to four VID/PID pairs specifying devices which the bootloader should ignore. If this matches a HUB then the HUB won’t be enumerated, causing all downstream devices to be excluded. This is intended to allow problematic (for example, very slow to enumerate) devices to be ignored during boot enumeration. This is specific to the bootloader and is not passed to the OS.

The format is a comma-separated list of hexadecimal values with the VID as most significant nibble. Spaces are not allowed. For example, `034700a0,a4231234`

Default: `""`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-usb-msd-discover-timeout:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > USB_MSD_DISCOVER_TIMEOUT

If no USB mass storage devices are found within this timeout then USB-MSD is stopped and the next boot-mode is selected.

Minimum: `5000` (5 seconds)

Default: `20000` (20 seconds)

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-usb-msd-lun-timeout:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > USB_MSD_LUN_TIMEOUT

How long to wait in milliseconds before advancing to the next LUN, for example, a multi-slot SD-CARD reader. This is still being tweaked but might help speed up boot if old/slow devices are connected as well as a fast USB-MSD device containing the OS.

Minimum: `100`

Default: `2000` (2 seconds)

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-usb-msd-pwr-off-time:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > USB_MSD_PWR_OFF_TIME

Raspberry Pi 4 only.

When the Raspberry Pi is rebooted, USB power is switched off by the hardware. A short power-off time can cause problems with some USB devices so this parameter can be used to force a longer power off, as though the cable was physically removed.

On Raspberry Pi 4 version 1.3 and older, the configurable/long power off requires the XHCI controller to be enabled so there is actually a short power off followed by a longer configurable power off. You can skip the longer configurable power off by setting this parameter to zero.

On newer revisions the hardware ensures that USB power is off from reboot and the bootloader only enables power after this timeout has elapsed. This is happens after memory is initialised ensuring that USB power is off for at least two seconds. Therefore, this parameter generally has no effect on newer hardware revisions.

Minimum: `0`

Maximum: `5000`

Default: `1000` (1 second)

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-usb-msd-startup-delay:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > USB_MSD_STARTUP_DELAY

If defined, delays USB enumeration for the given timeout after the USB host controller has initialised. If a USB hard disk drive takes a long time to initialise and triggers USB timeouts then this delay can be used to give the driver additional time to initialise. It might also be necessary to increase the overall USB timeout (`USB_MSD_DISCOVER_TIMEOUT`).

Minimum: `0`

Maximum: `30000` (30 seconds)

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-vl805:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > VL805

Compute Module 4 only.

If the `VL805` property is set to `1` then the bootloader will search for a VL805 PCIe XHCI controller and attempt to initialise it with VL805 firmware embedded in the bootloader EEPROM. This enables industrial designs to use VL805 XHCI controllers without providing a dedicated SPI EEPROM for the VL805 firmware.

On Compute Module 4 the bootloader never writes to the dedicated VL805 SPI EEPROM. This option just configures the controller to load the firmware from SDRAM.

Do not use this option if the VL805 XHCI controller has a dedicated EEPROM. It will fail to initialise because the VL805 ROM will attempt to use a dedicated SPI EEPROM if fitted.

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-vl805:002

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > VL805

The embedded VL805 firmware assumes the same USB configuration as Raspberry Pi 4B (two USB 3.0 ports and four USB 2.0 ports). There is no support for loading alternate VL805 firmware images, a dedicated VL805 SPI EEPROM should be used instead for such configurations.

Default: `0`

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-xhci-debug:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > XHCI_DEBUG

This property is a bit-field which controls the verbosity of USB debug messages for mass storage boot-mode. Enabling all of these messages generates a huge amount of log data which will slow down booting and might even cause boot to fail. For verbose logs it’s best to use `NETCONSOLE`.

Value | Log
`0x1` | USB descriptors

Value | Log
`0x2` | Mass storage mode state machine

Value | Log
`0x4` | Mass storage mode state machine – verbose

Value | Log
`0x8` | All USB requests

Value | Log
`0x10` | Device and hub state machines

Value | Log
`0x20` | All xHCI TRBs (VERY VERBOSE)

Value | Log
`0x40` | All xHCI events (VERY VERBOSE)

To combine values, add them together. For example:

# Enable mass storage and USB descriptor logging
XHCI_DEBUG=0x3

Default: `0x0` (no USB debug messages enabled)

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-sdram-banklow:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > SDRAM_BANKLOW

SDRAM_BANKLOW controls how the SDRAM banks are arranged within the system address space. The number of bank bits can be selectively mapped to being located in the MSBs of the address, or being located between the row and column address bits. This setting can significantly affect SDRAM performance.

When unset, the bootloader will choose the preferred option. This is currently 3 on Raspberry Pi 4 family and 1 on Raspberry Pi 5 family.

BANKLOW | Address Bit Mapping
`0` | Address = {bank[3:0], row, column}

BANKLOW | Address Bit Mapping
`1` | Address = {bank[3:1], row, bank[0], column}

BANKLOW | Address Bit Mapping
`2` | Address = {bank[3:2], row, bank[1:0], column}

BANKLOW | Address Bit Mapping
`3` | Address = {bank[3], row, bank[2:0], column}

BANKLOW | Address Bit Mapping
`4` | Address = {row, bank[3:0], column}

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-sdram-banklow:002

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > SDRAM_BANKLOW

This setting also causes the bootloader to add a setting for the number of NUMA regions to be used by the kernel ("numa=fake=<n>"). For best performance these settings should be left as default.

Note | On a Raspberry Pi 5 family device, if NUMA is not available in the kernel then performance will be adversely affected. Manually choosing SDRAM_BANKLOW=3 will mitigate this performance hit, although for highest performance, ensure NUMA is available.

Default: unset (use bootloader recommended setting)

## raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-config-txt-section:001

Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > [config.txt] section

After reading `config.txt` the GPU firmware `start4.elf` reads the bootloader EEPROM config and checks for a section called `[config.txt]`. If the `[config.txt]` section exists then the contents from the start of this section to the end of the file is appended in memory, to the contents of the `config.txt` file read from the boot partition. This can be used to automatically apply settings to every operating system, for example, dtoverlays.

Warning | If you configure the bootloader with an invalid configuration that fails to boot, you must re-flash the bootloader EEPROM with a valid configuration to boot.

Tip | Some configuration properties live in `config.txt`. For more information about those properties, see configuration properties.

## raspberry-pi:power-supply:001

Raspberry Pi computer hardware > Power supply

The power supply requirements differ by Raspberry Pi model. All models require a 5.1V supply, but the current required generally increases according to model. All models up to the Raspberry Pi 3 require a micro USB power connector, while Raspberry Pi 4, Raspberry Pi 400, and Raspberry Pi 5 use a USB-C connector.

The current consumed by each Raspberry Pi depends on the peripherals connected.

## raspberry-pi:power-supply-recommended-power-supplies:001

Raspberry Pi computer hardware > Power supply > Recommended power supplies

For Raspberry Pi 1, Raspberry Pi 2, and Raspberry Pi 3, we recommend the 2.5A micro USB supply. For Raspberry Pi 4 and Raspberry Pi 400, we recommend the 3A USB-C Supply for Raspberry Pi 4. For Raspberry Pi 5, we recommend the 27 W USB-C Power Supply.

Note | No Raspberry Pi models support USB-PPS.

Note | If you use a third-party USB-PD multi-port power supply, plugging an additional device into the supply when your Raspberry Pi is connected causes a renegotiation between the supply and the Raspberry Pi. If the Raspberry Pi is powered, this happens seamlessly. If the Raspberry Pi is powered down, this renegotiation can cause the Raspberry Pi to boot.

## raspberry-pi:power-supply-power-over-ethernet-poe-connector:001

Raspberry Pi computer hardware > Power supply > Power over Ethernet (PoE) connector

The Ethernet jack on Raspberry Pi 5 is PoE+ capable, supporting the IEEE 802.3at-2009 PoE standard.

The Ethernet jack on Raspberry Pi 4B and 3B+ is PoE capable, supporting the IEEE 802.3af-2003 PoE standard.

All Raspberry Pi models with a PoE-capable Ethernet jack require a HAT to draw power through the Ethernet port. For models that support PoE, we recommend the PoE HAT. For models that support PoE+, we recommend the PoE+ HAT.

## raspberry-pi:power-supply-typical-power-requirements:001

Raspberry Pi computer hardware > Power supply > Typical power requirements

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Raspberry Pi 1 Model A | 700mA | 500mA | 200mA

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Raspberry Pi 1 Model B | 1.2A | 500mA | 500mA

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Raspberry Pi 1 Model A+ | 700mA | 500mA | 180mA

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Raspberry Pi 1 Model B+ | 1.8A | 1.2A | 330mA

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Raspberry Pi 2 Model B | 1.8A | 1.2A | 350mA

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Raspberry Pi 3 Model B | 2.5A | 1.2A | 400mA

## raspberry-pi:power-supply-typical-power-requirements:002

Raspberry Pi computer hardware > Power supply > Typical power requirements

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Raspberry Pi 3 Model A+ | 2.5A | Limited by PSU, board, and connector ratings only. | 350mA

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Raspberry Pi 3 Model B+ | 2.5A | 1.2A | 500mA

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Raspberry Pi 4 Model B | 3.0A | 1.2A | 600mA

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Raspberry Pi 5 | 5.0A | 1.6A (600mA if using a 3A power supply) | 800mA

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Pi 400 | 3.0A | 1.2A | 800mA

## raspberry-pi:power-supply-typical-power-requirements:003

Raspberry Pi computer hardware > Power supply > Typical power requirements

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Pi 500 | 5.0A | 1.6A (600mA if using a 3A power supply) | 800mA

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Pi 500+ | 5.0A | 1.6A | 800mA (with LEDs off and SSD inactive)

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Zero | 1.2A | Limited by PSU, board, and connector ratings only | 100mA

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Zero W | 1.2A | Limited by PSU, board, and connector ratings only. | 150mA

Product | Recommended PSU current capacity | Maximum total USB peripheral current draw | Typical bare-board active current consumption
Zero 2 W | 2A | Limited by PSU, board, and connector ratings only. | 350mA

## raspberry-pi:power-supply-typical-power-requirements:004

Raspberry Pi computer hardware > Power supply > Typical power requirements

Note | Raspberry Pi 5 provides 1.6 A of power to downstream USB peripherals when connected to a power supply capable of 5 A at +5 V (25 W). When connected to any other compatible power supply, Raspberry Pi 5 restricts downstream USB devices to 600 mA of power.

The power requirements of a Raspberry Pi increase as you use its interfaces and attach peripherals to it.

Most Raspberry Pi computers provide enough current to power standard USB devices such as keyboards, mice, and basic adapters. However, high-demand devices — including modems, external drives, and high-powered antennae — require additional power.

To check the current status of power output to the USB ports on your Raspberry Pi 5, run:

$ vcgencmd get_config usb_max_current_enable

Before connecting peripherals, check their power ratings and choose a power supply accordingly. If you’re unsure whether your power supply can deliver sufficient current, connect high-power devices using an externally powered USB hub. For more information, see USB accessories.

The following table lists typical power requirements for common onboard interfaces and official accessories:

Interface or peripheral | Typical current draw
GPIO pins (combined) | 50 mA maximum

## raspberry-pi:power-supply-typical-power-requirements:005

Raspberry Pi computer hardware > Power supply > Typical power requirements

Interface or peripheral | Typical current draw
GPIO pin (individual) | Up to 16 mA

Interface or peripheral | Typical current draw
HDMI port | 50 mA

Interface or peripheral | Typical current draw
Camera Module | 250 mA

Interface or peripheral | Typical current draw
Case fan | 60 mA at 5 V (300 mW)

Interface or peripheral | Typical current draw
USB keyboard or mouse | 100 mA to 1,000 mA

The following table describes the current (in amps) drawn by different Raspberry Pi models across various workloads:

 |  | Raspberry Pi 1B+ | Raspberry Pi 2B | Raspberry Pi 3B | Raspberry Pi Zero | Raspberry Pi 4B
Boot | Max | 0.26 | 0.40 | 0.75 | 0.20 | 0.85

 |  | Raspberry Pi 1B+ | Raspberry Pi 2B | Raspberry Pi 3B | Raspberry Pi Zero | Raspberry Pi 4B
 | Avg | 0.22 | 0.22 | 0.35 | 0.15 | 0.7

## raspberry-pi:power-supply-typical-power-requirements:006

Raspberry Pi computer hardware > Power supply > Typical power requirements

 |  | Raspberry Pi 1B+ | Raspberry Pi 2B | Raspberry Pi 3B | Raspberry Pi Zero | Raspberry Pi 4B
Idle | Avg | 0.20 | 0.22 | 0.30 | 0.10 | 0.6

 |  | Raspberry Pi 1B+ | Raspberry Pi 2B | Raspberry Pi 3B | Raspberry Pi Zero | Raspberry Pi 4B
Video playback (H.264) | Max | 0.30 | 0.36 | 0.55 | 0.23 | 0.85

 |  | Raspberry Pi 1B+ | Raspberry Pi 2B | Raspberry Pi 3B | Raspberry Pi Zero | Raspberry Pi 4B
 | Avg | 0.22 | 0.28 | 0.33 | 0.16 | 0.78

 |  | Raspberry Pi 1B+ | Raspberry Pi 2B | Raspberry Pi 3B | Raspberry Pi Zero | Raspberry Pi 4B
Stress | Max | 0.35 | 0.82 | 1.34 | 0.35 | 1.25

## raspberry-pi:power-supply-typical-power-requirements:007

Raspberry Pi computer hardware > Power supply > Typical power requirements

 |  | Raspberry Pi 1B+ | Raspberry Pi 2B | Raspberry Pi 3B | Raspberry Pi Zero | Raspberry Pi 4B
 | Avg | 0.32 | 0.75 | 0.85 | 0.23 | 1.2

 |  | Raspberry Pi 1B+ | Raspberry Pi 2B | Raspberry Pi 3B | Raspberry Pi Zero | Raspberry Pi 4B
Halt current |  |  |  | 0.10 | 0.055 | 0.023

Note | These measurements are based on a standard Raspberry Pi OS image (current as of 26 February 2016, or June 2019 for Raspberry Pi 4), at room temperature, with the Raspberry Pi connected to an HDMI monitor, USB keyboard, and USB mouse. Raspberry Pi 3 Model B was connected to a wireless LAN access point, and Raspberry Pi 4 was connected to Ethernet. All power measurements are approximate and don’t include power drawn by additional USB devices; total power consumption can exceed these figures if additional USB devices or a HAT are attached.

## raspberry-pi:power-supply-typical-power-requirements-extra-pmic-features-on-raspberry-pi-4-raspberry-pi-5-and-compute-module-4:001

Raspberry Pi computer hardware > Power supply > Typical power requirements > Extra PMIC features on Raspberry Pi 4, Raspberry Pi 5 and Compute Module 4

Extra PMIC features on Raspberry Pi 4, Raspberry Pi 5 and Compute Module 4

A range of PMIC devices have been used on Raspberry Pi 4, Raspberry Pi 5, and CM4. All the PMICs provide extra functionality alongside that of voltage supply. This document describes how to access these features in software.

## raspberry-pi:power-supply-typical-power-requirements-decrease-raspberry-pi-5-wattage-when-turned-off:001

Raspberry Pi computer hardware > Power supply > Typical power requirements > Decrease Raspberry Pi 5 wattage when turned off

By default, the Raspberry Pi 5 consumes around 1 W to 1.4 W of power when turned off. This can be decreased by manually editing the EEPROM configuration with `sudo rpi-eeprom-config -e`. Modify the settings to add:

POWER_OFF_ON_HALT=1

This should drop the power consumption when powered down to around 0.01 W.

## raspberry-pi:power-supply-power-supply-warnings:001

Raspberry Pi computer hardware > Power supply > Power supply warnings

On all models of Raspberry Pi since the Raspberry Pi B+ (2014) except the Zero range, there is low-voltage detection circuitry that will detect if the supply voltage drops below 4.63 V (±5%). This will result in an entry being added to the kernel log.

If you see warnings, switch to a higher quality power supply and cable. Low quality power supplies can corrupt storage or cause unpredictable behaviour within the Raspberry Pi.

Voltages can drop for a variety of reasons. You might have plugged in too many high-demand USB devices. The power supply could be inadequate. Or the power supply cable could use wires that are too thin.

## raspberry-pi:power-supply-power-supply-warnings-making-a-more-resilient-file-system:001

Raspberry Pi computer hardware > Power supply > Power supply warnings > Making a more resilient file system

Making a more resilient file system

Raspberry Pi devices are frequently used as data storage and monitoring devices, often in places where sudden power-downs can occur. As with any computing device, power dropouts can cause storage corruption.

This white paper provides some options on how to prevent data corruption under these and other circumstances by selecting appropriate file systems and setups to ensure data integrity.

## raspberry-pi:power-supply-power-supplies-and-raspberry-pi-os:001

Raspberry Pi computer hardware > Power supply > Power supplies and Raspberry Pi OS

The bootloader passes information about the power supply through device-tree `/proc/device-tree/chosen/power`. Users will typically not read this directly.

The max current in mA

A dump of the PDOs – debug for advanced users

Whether the current limiter was set to high or low

Whether any USB over current occurred during boot before transferring control to the OS

The PMIC reset reason, for example, watchdog, over- or under-voltage, over-temperature

The PMIC has built-in ADCs that, among other things, can measure the supply voltage `EXT5V_V`. Use the following command to view ADC measurements:

$ vcgencmd pmic_read_adc

You can’t see USB current or anything else connected directly to 5V, because this bypasses the PMIC. You should not expect this to add up to the wattage of the source power supply. However, it can be useful to monitor things like the core voltage.

## raspberry-pi:power-supply-back-powering:001

Raspberry Pi computer hardware > Power supply > Back-powering

The USB specification requires that USB devices must not supply current to upstream devices. If a USB device does supply current to an upstream device, then this is called back-powering. Often this happens when a badly-made powered USB hub is connected, and will result in the powered USB hub supplying power to the host Raspberry Pi. We don’t recommended this because power supplied to the Raspberry Pi through the hub bypasses the protection circuitry built into the Raspberry Pi, leaving it vulnerable to damage in the event of a power surge.

