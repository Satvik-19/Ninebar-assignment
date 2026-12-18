# config.txt

## config-txt:what-is-config-txt:001

config.txt > What is config.txt?

Instead of the BIOS found on a conventional PC, Raspberry Pi devices use a configuration file called `config.txt`. The GPU reads `config.txt` before the Arm CPU and Linux initialise. Raspberry Pi OS looks for this file in the boot partition, located at `/boot/firmware/`.

You can edit `config.txt` directly from your Raspberry Pi OS installation. You can also remove the storage device and edit files in the boot partition, including `config.txt`, from a separate computer.

Changes to `config.txt` only take effect after a reboot. You can view the current active settings using the following commands:

displays a specific config value, for example, `vcgencmd get_config arm_freq`

lists all non-zero integer config options (non-zero)

lists all non-null string config options

Note | Not all config settings can be retrieved using `vcgencmd`.

## config-txt:what-is-config-txt:002

config.txt > What is config.txt?

Some legacy `config.txt` options are no longer officially supported. These are listed in Legacy config.txt options and aren’t included in this article.

## config-txt:what-is-config-txt-file-format:001

config.txt > What is config.txt? > File format

The `config.txt` file is read by the early-stage boot firmware, so it uses a very simple file format: a single `property=value` statement on each line, where `value` is either an integer or a string. You can add comments, or comment out existing config values, by starting a line with the `#` character.

There is a 98-character line length limit for entries. Raspberry Pi OS ignores any characters past this limit.

Here is an example file:

# Enable audio (loads snd_bcm2835)
dtparam=audio=on

# Automatically load overlays for detected cameras
camera_auto_detect=1

# Automatically load overlays for detected DSI displays
display_auto_detect=1

# Enable DRM VC4 V3D driver
dtoverlay=vc4-kms-v3d

## config-txt:what-is-config-txt-advanced-features-include:001

config.txt > What is config.txt? > Advanced features > include

Causes the content of the specified file to be inserted into the current file.

For example, adding the line `include extraconfig.txt` to `config.txt` will include the content of `extraconfig.txt` file in the `config.txt` file.

Note | The `bootcode.bin` or EEPROM bootloaders do not support the `include` directive. Settings which are handled by the bootloader will only take effect if they are specified in `config.txt` (rather than any additional included file): `bootcode_delay`, `gpu_mem`, `gpu_mem_256`, `gpu_mem_512`, `gpu_mem_1024`, `total_mem`, `sdram_freq`, `start_x`, `start_debug`, `start_file`, `fixup_file`, `uart_2ndstage`.

## config-txt:what-is-config-txt-advanced-features-conditional-filtering:001

config.txt > What is config.txt? > Advanced features > Conditional filtering

Conditional filters are covered in the conditionals section.

## config-txt:autoboot-txt:001

config.txt > autoboot.txt

`autoboot.txt` is an optional configuration file placed in the initial boot partition that can be used to specify the `boot_partition` number.

This file can be used in conjunction with the `tryboot` feature to implement A/B booting for fail-safe operating system upgrades. It is a native bootloader and firmware capability that operates independently of third-party multi-boot managers.

Note | The `autoboot.txt` file only controls which boot partition the bootloader selects. Building a resilient, production-ready A/B update system requires dedicated partition layouts (such as redundant boot and root filesystems) and update tooling. For an automated solution, see A/B Boot Update and the rpi-image-gen tool.

The `autoboot.txt` file supports the `[all]`, `[none]`, and `[tryboot]` conditional filters.

See also the TRYBOOT boot flow.

## config-txt:autoboot-txt-boot-partition:001

config.txt > autoboot.txt > boot_partition

Specifies the partition number for booting unless the partition number was already specified as a parameter to the `reboot` command (for example, `sudo reboot 2`).

Partition numbers start at `1`. Specifying partition `0` instructs the bootloader to pick the default partition, which resolves to the first bootable FAT partition (normally partition 1).

Bootable partitions must be formatted as FAT12, FAT16, or FAT32 and contain a `start.elf` file (or a `config.txt` file on Raspberry Pi 5) in order for the bootloader to classify them as bootable.

## config-txt:autoboot-txt-connection-to-cmdline-txt-and-root-filesystem-selection:001

config.txt > autoboot.txt > Connection to cmdline.txt and root filesystem selection

The bootloader only reads `autoboot.txt` to locate the target boot partition. It doesn’t parse or act on `cmdline.txt` beyond passing its arguments to the operating system kernel.

Root partition selection (`root=…​`) is handled by the kernel through `cmdline.txt`. In a dual-slot A/B system, each boot partition typically contains its own independent `cmdline.txt` file pointing to its corresponding root partition. Alternatively, if identical files are used on each boot partition, you can use the `[boot_partition=N]` conditional filter in `config.txt` to select an alternate `cmdline.txt`:

[boot_partition=2]
cmdline=cmdline_rootfs_a.txt

[boot_partition=3]
cmdline=cmdline_rootfs_b.txt

## config-txt:autoboot-txt-tryboot-a-b:001

config.txt > autoboot.txt > tryboot_a_b

Set this property to `1` to load the normal `config.txt` and `boot.img` files instead of `tryboot.txt` and `tryboot.img` when the `tryboot` flag is set.

This enables the `tryboot` switch to be made at the partition level rather than the file level, without having to modify configuration files in the A/B partitions.

## config-txt:autoboot-txt-example-update-flow-for-a-b-booting:001

config.txt > autoboot.txt > Example update flow for A/B booting

Consider an A/B partition layout such as the following:

Partition 1 (FAT): Initial bootloader partition containing `autoboot.txt`.

Partition 2 (FAT): Slot A boot partition (`boot_partition=2`), containing firmware, kernel, and a `cmdline.txt` pointing to Root A.

Partition 3 (FAT): Slot B boot partition (`boot_partition=3`), containing firmware, kernel, and a `cmdline.txt` pointing to Root B.

Partition 4: Slot A root filesystem partition (Root A).

Partition 5: Slot B root filesystem partition (Root B).

Partition 6: An optional persistent data partition.

Initial `autoboot.txt`:

[all]
tryboot_a_b=1
boot_partition=2
[tryboot]
boot_partition=3

## config-txt:autoboot-txt-example-update-flow-for-a-b-booting-installing-the-update:001

config.txt > autoboot.txt > Example update flow for A/B booting > Installing the update

The system boots into partition 2 by default. A hypothetical update service then:

Installs the next version of the OS into partition 3 (and its corresponding root partition).

Tests the update by executing a tryboot reboot:

$ sudo reboot "0 tryboot"

## config-txt:autoboot-txt-example-update-flow-for-a-b-booting-committing-or-cancelling-the-update:001

config.txt > autoboot.txt > Example update flow for A/B booting > Committing or cancelling the update

The system boots from partition 3 because the `[tryboot]` filter in `autoboot.txt` evaluates to true.

If `tryboot` is active (`/proc/device-tree/chosen/bootloader/tryboot` equals `1`) and we’ve booted from the `tryboot` partition (`/proc/device-tree/chosen/bootloader/partition` matches the `boot_partition` set in the `[tryboot]` section of `autoboot.txt`): * The hypothetical update service would then validate system health. * If successful: Update `autoboot.txt` to swap the default and tryboot partitions, committing the update. * If failed: Perform a normal reboot without altering `autoboot.txt`. The `tryboot` flag is automatically cleared, causing the system to revert to booting from partition 2.

Updated `autoboot.txt` after committing:

[all]
tryboot_a_b=1
boot_partition=3
[tryboot]
boot_partition=2

## config-txt:autoboot-txt-example-update-flow-for-a-b-booting-committing-or-cancelling-the-update:002

config.txt > autoboot.txt > Example update flow for A/B booting > Committing or cancelling the update

Tip | Properties located under `/proc/device-tree/chosen/bootloader/` (such as `tryboot` and `partition`) are stored as raw 32-bit big-endian binary integers. Viewing them with tools like `cat` produces non-printable characters or appears blank. To read these integer values from a shell script, use: Copy to Clipboard `printf "%d\n" "0x$(od /proc/device-tree/chosen/bootloader/tryboot -v -An -t x1 | tr -d ' ')"`

## config-txt:common-options-common-display-options-hdmi-enable-4kp60:001

config.txt > Common options > Common display options > hdmi_enable_4kp60

Note | This option applies only to Raspberry Pi 4B, Compute Module 4, Compute Module 4S, and Raspberry Pi 400.

By default, when connected to a 4K monitor, certain models select a 30 Hz refresh rate. Use this option to allow selection of 60 Hz refresh rates. Models impacted by this setting only support 4Kp60 output on HDMI0. Enabling this setting increases power consumption and temperature.

## config-txt:common-options-common-hardware-configuration-options-camera-auto-detect:001

config.txt > Common options > Common hardware configuration options > camera_auto_detect

By default, Raspberry Pi OS includes a line in `/boot/firmware/config.txt` that enables this setting.

When enabled, the firmware will automatically load overlays for recognised CSI cameras.

To disable, set `camera_auto_detect=0` (or remove `camera_auto_detect=1`).

## config-txt:common-options-common-hardware-configuration-options-display-auto-detect:001

config.txt > Common options > Common hardware configuration options > display_auto_detect

By default, Raspberry Pi OS includes a line in `/boot/firmware/config.txt` that enables this setting.

When enabled, the firmware will automatically load overlays for recognised DSI displays.

To disable, set `display_auto_detect=0` (or remove `display_auto_detect=1`).

## config-txt:common-options-common-hardware-configuration-options-dtoverlay:001

config.txt > Common options > Common hardware configuration options > dtoverlay

The `dtoverlay` option requests the firmware to load a named Device Tree overlay – a configuration file that can enable kernel support for built-in and external hardware. For example, `dtoverlay=vc4-kms-v3d` loads an overlay that enables the kernel graphics driver.

As a special case, if called with no value – `dtoverlay=` – the option marks the end of a list of overlay parameters. If used before any other `dtoverlay` or `dtparam` setting, it prevents the loading of any HAT overlay.

For more details, see DTBs, overlays and config.txt.

## config-txt:common-options-common-hardware-configuration-options-dtparam:001

config.txt > Common options > Common hardware configuration options > dtparam

Device Tree configuration files for Raspberry Pi devices support various parameters for such things as enabling I2C and SPI interfaces. Many DT overlays are configurable using parameters. Both types of parameters can be supplied using the `dtparam` setting. In addition, overlay parameters can be appended to the `dtoverlay` option, separated by commas, but keep in mind the line length limit of 98 characters.

For more details, see DTBs, overlays and config.txt.

## config-txt:common-options-common-hardware-configuration-options-arm-boost:001

config.txt > Common options > Common hardware configuration options > arm_boost

Note | This option applies only to later Raspberry Pi 4B revisions, which include two-phase power delivery, and all revisions of Raspberry Pi 400.

By default, Raspberry Pi OS includes a line in `/boot/firmware/config.txt` that enables this setting on supported devices.

Some Raspberry Pi devices have a second switch-mode power supply for the SoC voltage rail. When enabled, increases the default turbo-mode clock from 1.5 GHz to 1.8 GHz.

To disable, set `arm_boost=0`.

## config-txt:common-options-common-hardware-configuration-options-power-force-3v3-pwm:001

config.txt > Common options > Common hardware configuration options > power_force_3v3_pwm

Note | This option applies only to Raspberry Pi 5, 500, 500+, and Compute Module 5.

Forces PWM on 3.3V output from the GPIO header or CSI connector.

To disable, set `power_force_3v3_pwm=0`.

## config-txt:boot-options-start-file-fixup-file:001

config.txt > Boot Options > start_file, fixup_file

These options specify the firmware files transferred to the VideoCore GPU prior to booting.

`start_file` specifies the VideoCore firmware file to use. `fixup_file` specifies the file used to fix up memory locations used in the `start_file` to match the GPU memory split.

The `start_file` and the `fixup_file` are a matched pair – using unmatched files will stop the board from booting. This is an advanced option, so we advise that you use `start_x` and `start_debug` rather than this option.

## config-txt:boot-options-start-file-fixup-file:002

config.txt > Boot Options > start_file, fixup_file

Note | Cut-down firmware (`start*cd.elf` and `fixup*cd.dat`) cannot be selected this way – the system will fail to boot. The only way to enable the cut-down firmware is to specify `gpu_mem=16`. The cut-down firmware removes support for codecs, 3D and debug logging as well as limiting the initial early-boot framebuffer to 1080p @16bpp – although KMS can replace this with up to 32bpp 4K framebuffer(s) at a later stage as with any firmware.

Note | The firmware for Raspberry Pi 5, 500, 500+, and Compute Module 5 is stored within the bootloader EEPROM image, not in the boot partition. These devices ignore the `start*.elf` and `fixup*.dat` files in the boot partition, and ignore the `start_file` and `fixup_file` options in `config.txt`. To update the firmware on these devices, update the bootloader EEPROM. For more information, see Update the bootloader configuration.

## config-txt:boot-options-cmdline:001

config.txt > Boot Options > cmdline

`cmdline` is the alternative filename on the boot partition from which to read the kernel command line string; the default value is `cmdline.txt`.

## config-txt:boot-options-kernel:001

config.txt > Boot Options > kernel

`kernel` is the alternative filename on the boot partition for loading the kernel. The default value on the Raspberry Pi 1, Zero and Zero W, and Raspberry Pi Compute Module 1 is `kernel.img`. The default value on the Raspberry Pi 2, 3, 3+ and Zero 2 W, and Raspberry Pi Compute Modules 3 and 3+ is `kernel7.img`. The default value on the Raspberry Pi 4 and 400, and Raspberry Pi Compute Module 4 is `kernel8.img`, or `kernel7l.img` if `arm_64bit` is set to 0.

The Raspberry Pi 5, 500, 500+, and Compute Module 5 firmware defaults to loading `kernel_2712.img` because this image contains optimisations specific to those models (for example, 16K page-size). If this file is not present, then the common 64-bit kernel (`kernel8.img`) will be loaded instead.

## config-txt:boot-options-arm-64bit:001

config.txt > Boot Options > arm_64bit

If set to 1, the kernel will be started in 64-bit mode. Setting to 0 selects 32-bit mode.

In 64-bit mode, the firmware will choose an appropriate kernel (for example, `kernel8.img`), unless there is an explicit `kernel` option defined, in which case that is used instead.

Defaults to 1 on Raspberry Pi 4, 400, and Compute Module 4 and 4S platforms. Defaults to 0 on all other platforms. However, if the name given in an explicit `kernel` option matches one of the known kernels then `arm_64bit` is set accordingly.

64-bit kernels come in the following forms:

uncompressed image files

gzip archives of an image

Both forms can use the `img` file extension; the bootloader recognises archives using signature bytes at the start of the file.

The following Raspberry Pi models support this flag:

2B rev 1.2

3B

3A+

3B+

4B

400

Zero 2 W

Compute Module 3

Compute Module 3+

Compute Module 4

Compute Module 4S

## config-txt:boot-options-arm-64bit:002

config.txt > Boot Options > arm_64bit

Flagship models since Raspberry Pi 5, Compute Modules since CM5, and Keyboard models since Raspberry Pi 500 only support the 64-bit kernel. Models that only support a 64-bit kernel ignore this flag.

## config-txt:boot-options-armstub:001

config.txt > Boot Options > armstub

`armstub` is the filename on the boot partition from which to load the Arm stub. The default Arm stub is stored in firmware and is selected automatically based on the Raspberry Pi model and various settings.

The stub is a small piece of Arm code that is run before the kernel. Its job is to set up low-level hardware like the interrupt controller before passing control to the kernel.

## config-txt:boot-options-ramfsfile:001

config.txt > Boot Options > ramfsfile

`ramfsfile` is the optional filename on the boot partition of a `ramfs` to load.

Note | Newer firmware supports the loading of multiple `ramfs` files. You should separate the multiple file names with commas, taking care not to exceed the 80-character line length limit. All the loaded files are concatenated in memory and treated as a single `ramfs` blob. More information is available on the forums.

## config-txt:boot-options-ramfsaddr:001

config.txt > Boot Options > ramfsaddr

`ramfsaddr` is the memory address to which the `ramfsfile` should be loaded.

## config-txt:boot-options-initramfs:001

config.txt > Boot Options > initramfs

Note | Building and updating `initramfs` is considered an advanced technique that’s undertaken only by experienced users. It isn’t officially supported by Raspberry Pi and we therefore don’t provide instructions for it.

The `initramfs` command specifies both the ramfs filename and the memory address to which to load it. It performs the actions of both `ramfsfile` and `ramfsaddr` in one parameter. The address can also be `followkernel` (or `0`) to place it in memory after the kernel image. Example values are: `initramfs initramf.gz 0x00800000` or `initramfs init.gz followkernel`. As with `ramfsfile`, newer firmwares allow the loading of multiple files by comma-separating their names.

Note | This option uses different syntax from all the other options, and you should not use the `=` character here.

## config-txt:boot-options-auto-initramfs:001

config.txt > Boot Options > auto_initramfs

If `auto_initramfs` is set to `1`, the firmware looks for an `initramfs` file to match the kernel. The file must be in the same location as the kernel image, and the name is derived from the name of the kernel by replacing the `kernel` prefix with `initramfs`, and removing any extension such as `.img`. For example, `kernel8.img` requires `initramfs8`. You can make use of `auto_initramfs` with custom kernel names provided the names begin with `kernel` and `initramfs` respectively and everything else matches (except for the absence of the file extension on the initramfs). Otherwise, an explicit `initramfs` statement is required.

## config-txt:boot-options-disable-poe-fan:001

config.txt > Boot Options > disable_poe_fan

By default, a probe on the I2C bus will happen at startup, even when a PoE HAT is not attached. Setting this option to 1 disables control of a PoE HAT fan through I2C (on pins ID_SD & ID_SC). If you are not intending to use a PoE HAT, this is a helpful way to minimise boot time.

## config-txt:boot-options-disable-splash:001

config.txt > Boot Options > disable_splash

If `disable_splash` is set to `1`, the rainbow splash screen will not be shown on boot. The default value is `0`.

## config-txt:boot-options-enable-uart:001

config.txt > Boot Options > enable_uart

`enable_uart=1` (in conjunction with `console=serial0,115200` in `cmdline.txt`) requests that the kernel creates a serial console, accessible using GPIOs 14 and 15 (pins 8 and 10 on the 40-pin header). Editing `cmdline.txt` to remove the line `quiet` enables boot messages from the kernel to also appear there. See also `uart_2ndstage`.

## config-txt:boot-options-force-eeprom-read:001

config.txt > Boot Options > force_eeprom_read

Set this option to `0` to prevent the firmware from trying to read an I2C HAT EEPROM (connected to pins ID_SD & ID_SC) at power up. See also `disable_poe_fan`.

## config-txt:boot-options-os-prefix:001

config.txt > Boot Options > os_prefix

`os_prefix` is an optional setting that allows you to choose between multiple versions of the kernel and Device Tree files installed on the same card. Any value in `os_prefix` is prepended to the name of any operating system files loaded by the firmware, where "operating system files" is defined to mean kernels, `initramfs`, `cmdline.txt`, `.dtbs` and overlays. The prefix would commonly be a directory name, but it could also be part of the filename such as "test-". For this reason, directory prefixes must include the trailing `/` character.

## config-txt:boot-options-os-prefix:002

config.txt > Boot Options > os_prefix

In an attempt to reduce the chance of a non-bootable system, the firmware first tests the supplied prefix value for viability – unless the expected kernel and .dtb can be found at the new location/name, the prefix is ignored (set to ""). A special case of this viability test is applied to overlays, which will only be loaded from `${os_prefix}${overlay_prefix}` (where the default value of `overlay_prefix` is "overlays/") if `${os_prefix}${overlay_prefix}README` exists, otherwise it ignores `os_prefix` and treats overlays as shared.

(The reason the firmware checks for the existence of key files rather than directories when checking prefixes is twofold: the prefix can’t be a directory, and not all boot methods support testing for the existence of a directory.)

Note | Any user-specified OS file can bypass all prefixes by using an absolute path (with respect to the boot partition) – just start the file path with a `/`, for example, `kernel=/my_common_kernel.img`.

## config-txt:boot-options-os-prefix:003

config.txt > Boot Options > os_prefix

See also `overlay_prefix` and `upstream_kernel`.

## config-txt:boot-options-otg-mode-raspberry-pi-4-only:001

config.txt > Boot Options > otg_mode (Raspberry Pi 4 only)

USB On-The-Go (often abbreviated to OTG) is a feature that allows supporting USB devices with an appropriate OTG cable to configure themselves as USB hosts. On older Raspberry Pi devices, a single USB 2.0 controller was used in both USB host and device mode.

A high-performance USB 3.0 controller, attached using PCIe, drives the main USB ports on Raspberry Pi 4B and later, and on Raspberry Pi 400 and later. The legacy USB 2.0 controller is still available on the USB-C power connector for use as a device (`otg_mode=0`, the default). Raspberry Pi Compute Module 4 and earlier do not include the USB 3.0 controller.

`otg_mode=1` requests that a more capable XHCI USB 2.0 controller is used as an alternative host controller on that USB-C connector.

Note | By default, Raspberry Pi OS includes a line in `/boot/firmware/config.txt` that enables this setting on Compute Module 4.

## config-txt:boot-options-overlay-prefix:001

config.txt > Boot Options > overlay_prefix

Specifies a subdirectory/prefix from which to load overlays, and defaults to `overlays/` (note the trailing `/`). If used in conjunction with `os_prefix`, the `os_prefix` comes before the `overlay_prefix`; for example, `dtoverlay=disable-bt` attempts to load `${os_prefix}${overlay_prefix}disable-bt.dtbo`.

Note | Unless `${os_prefix}${overlay_prefix}README` exists, overlays are shared with the main OS (that is, `os_prefix` is ignored).

## config-txt:boot-options-configuration-properties:001

config.txt > Boot Options > Configuration Properties

Raspberry Pi 5 requires a `config.txt` file to be present to indicate that the partition is bootable.

## config-txt:boot-options-configuration-properties-boot-ramdisk:001

config.txt > Boot Options > Configuration Properties > boot_ramdisk

If this property is set to `1` then the bootloader will attempt load a ramdisk file called `boot.img` containing the boot filesystem. Subsequent files (for example, `start4.elf`) are read from the ramdisk instead of the original boot file system.

The primary purpose of `boot_ramdisk` is to support `secure-boot`, however, unsigned `boot.img` files can also be useful to Network Boot or `RPIBOOT` configurations.

The maximum size for a ramdisk file is 180 MB for Raspberry Pi 4 and later, and 128 MB for earlier devices. However, on devices with limited memory, for example, 256 MB, we recommend that you use a small ramdisk file, for example, 32 MB.

`boot.img` files are raw disk `.img` files. The recommended format is a plain FAT32 partition with no MBR.

The memory for the ramdisk filesystem is released before the operating system is started.

If TRYBOOT is selected then the bootloader will search for `tryboot.img` instead of `boot.img`.

## config-txt:boot-options-configuration-properties-boot-ramdisk:002

config.txt > Boot Options > Configuration Properties > boot_ramdisk

See also autoboot.txt.

For more information about `secure-boot` and creating `boot.img` files, see USBBOOT.

Default: `0`

## config-txt:boot-options-configuration-properties-boot-load-flags:001

config.txt > Boot Options > Configuration Properties > boot_load_flags

Experimental property for custom firmware (bare metal).

Bit 0 (0x1) indicates that the .elf file is custom firmware. This disables any compatibility checks (for example, is USB MSD boot supported) and resets PCIe before starting the executable.

Not relevant on Raspberry Pi 5 because there is no `start.elf` file.

Default: `0x0`

## config-txt:boot-options-configuration-properties-enable-rp1-uart:001

config.txt > Boot Options > Configuration Properties > enable_rp1_uart

Raspberry Pi 5 only.

When set to `1`, firmware initialises RP1 UART0 to 115200 bps and doesn’t reset RP1 before starting the OS (separately configurable using `pciex4_reset=1`). This makes it easier to get UART output on the 40-pin header in early boot-code, for instance during bare-metal debug.

Default: `0x0`

## config-txt:boot-options-configuration-properties-pciex4-reset:001

config.txt > Boot Options > Configuration Properties > pciex4_reset

Raspberry Pi 5 only.

By default, the PCIe x4 controller used by `RP1` is reset before starting the operating system. If this parameter is set to `0` then the reset is disabled allowing operating system or bare metal code to inherit the PCIe configuration setup from the bootloader.

Default: `1`

## config-txt:boot-options-configuration-properties-sha256:001

config.txt > Boot Options > Configuration Properties > sha256

If set to non-zero, enables the logging of SHA256 hashes for loaded files (the kernel, initramfs, Device Tree .dtb file, and overlays), as generated by the `sha256sum` utility. The logging output goes to the UART if enabled, and is also accessible through `sudo vclog --msg`. This option can be useful when debugging boot problems, but at the cost of potentially adding many seconds to the boot time. Defaults to 0 on all platforms.

## config-txt:boot-options-configuration-properties-uart-2ndstage:001

config.txt > Boot Options > Configuration Properties > uart_2ndstage

If `uart_2ndstage` is `1` then enable debug logging to the UART. This option also automatically enables UART logging in `start.elf`. This is also described on the Boot options page.

The `BOOT_UART` property also enables bootloader UART logging but does not enable UART logging in `start.elf` unless `uart_2ndstage=1` is also set.

Default: `0`

## config-txt:boot-options-configuration-properties-erase-eeprom:001

config.txt > Boot Options > Configuration Properties > erase_eeprom

If `erase_eeprom` is set to `1` then `recovery.bin` will erase the entire SPI EEPROM instead of flashing the bootloader image. This property has no effect during a normal boot.

Default: `0`

## config-txt:boot-options-configuration-properties-set-reboot-arg1:001

config.txt > Boot Options > Configuration Properties > set_reboot_arg1

Raspberry Pi 5 only.

Sets the value of `boot_arg1` to be passed through a reset-safe register to the bootloader after a reboot. See `boot_arg1` for more details.

To set the reboot argument at runtime without editing `config.txt`, you can use `vcmailbox`. For example, to set `boot_arg1` to `42` on the next reboot:

$ sudo vcmailbox 0x0003808c 8 8 1 42

Default: ``

## config-txt:boot-options-configuration-properties-set-reboot-order:001

config.txt > Boot Options > Configuration Properties > set_reboot_order

Raspberry Pi 5 only.

Sets the value of BOOT_ORDER to be passed through a reset-safe register to the bootloader after a reboot. As with `tryboot`, this is a one-time setting and is automatically cleared after use.

This property could be used to debug different BOOT_ORDER settings. Alternatively, it could be used in a provisioning system which has control over power and the `nRPIBOOT` GPIO to override the boot mode without specifying conditional filter statements in the EEPROM config.

To set the reboot order at runtime without editing `config.txt`, you can use `vcmailbox`. For example, to test network boot on the next reboot:

$ sudo vcmailbox 0x0003808b 4 4 0xf4612
$ sudo reboot

Default: ``

## config-txt:boot-options-configuration-properties-kernel-watchdog-timeout:001

config.txt > Boot Options > Configuration Properties > kernel_watchdog_timeout

If set to a non-zero value (in seconds), this property enables a hardware watchdog timer that is handed over to the operating system (OS) at boot. If the OS does not regularly "kick" or reset the watchdog, the system will be reset after the specified timeout.

This property sets the `systemd` `watchdog.open_timeout` parameter, which controls how long the OS has to initialise and start servicing the watchdog. The value is passed to the OS through the kernel command line. For ongoing operation, the OS must also regularly reset the watchdog, typically controlled by the `RuntimeWatchdogSec` parameter in `systemd`. For more information, see systemd watchdog documentation.

## config-txt:boot-options-configuration-properties-kernel-watchdog-timeout:002

config.txt > Boot Options > Configuration Properties > kernel_watchdog_timeout

Note | On Raspberry Pi OS Bookworm, the `RuntimeWatchdogSec` parameter is not enabled by default and this setting must be configured first in `/etc/systemd/system.conf` before the firmware kernel watchdog can be used. If both `BOOT_WATCHDOG_TIMEOUT` (EEPROM/bootloader setting, only supported on Raspberry Pi 4 and 5) and `kernel_watchdog_timeout` are set, the bootloader will seamlessly hand over from the bootloader watchdog to the kernel watchdog at the point the OS is started. This provides continuous watchdog coverage from power-on through to OS runtime. It is preferred to use `kernel_watchdog_timeout` rather than `dtparam=watchdog` because `kernel_watchdog_timeout` explicitly sets the `open_timeout` parameter, ensuring the watchdog is active until systemd takes over.

This is useful for ensuring that the system can recover from OS hangs or crashes after the boot process has completed.

Default: `0` (disabled)

## config-txt:boot-options-configuration-properties-kernel-watchdog-partition:001

config.txt > Boot Options > Configuration Properties > kernel_watchdog_partition

If the kernel watchdog triggers (specifically, the OS fails to reset the watchdog within the timeout), this property specifies the partition number to boot from after the reset. This allows for automatic failover to a recovery or alternate partition.

You can use this in conjunction with the expression filter to apply different settings or select a different boot flow when the watchdog triggers a reboot to a specific partition.

See also the PARTITION property for more information about how to use high partition numbers to detect a watchdog trigger.

Default: `0` (default partition)

## config-txt:boot-options-configuration-properties-eeprom-write-protect:001

config.txt > Boot Options > Configuration Properties > eeprom_write_protect

Configures the EEPROM `write status register`. This can be set either to mark the entire EEPROM as write-protected, or to clear write-protection.

This option must be used in conjunction with the EEPROM `/WP` pin which controls updates to the EEPROM `Write Status Register`. Pulling `/WP` low (CM4 `EEPROM_nWP` or on a Raspberry Pi 4 `TP5`) does NOT write-protect the EEPROM unless the `Write Status Register` has also been configured.

See the Winbond W25x40cl or Winbond W25Q16JV datasheets for further details.

`eeprom_write_protect` settings in `config.txt` for `recovery.bin`.

Value | Description
1 | Configures the write protect regions to cover the entire EEPROM.

Value | Description
0 | Clears the write protect regions.

Value | Description
-1 | Do nothing.

Note | `flashrom` does not support clearing of the write-protect regions and will fail to update the EEPROM if write-protect regions are defined.

## config-txt:boot-options-configuration-properties-eeprom-write-protect:002

config.txt > Boot Options > Configuration Properties > eeprom_write_protect

On Raspberry Pi 5 `/WP` is pulled low by default and consequently write-protect is enabled as soon as the `Write Status Register` is configured. To clear write-protect pull `/WP` high by connecting `TP14` and `TP1`.

Default: `-1`

## config-txt:boot-options-configuration-properties-os-check:001

config.txt > Boot Options > Configuration Properties > os_check

On Raspberry Pi 5 the firmware automatically checks for a compatible Device Tree file before attempting to boot from the current partition. Otherwise, older non-compatible kernels would be loaded and then hang. To disable this check (for example, for bare-metal development), set `os_check=0` in config.txt

Default: `1`

## config-txt:boot-options-configuration-properties-bootloader-update:001

config.txt > Boot Options > Configuration Properties > bootloader_update

You can set this option to 0 to block self-update without requiring the EEPROM configuration to be updated. This is sometimes useful when updating multiple Raspberry Pi devices through network boot because this option can be controlled per Raspberry Pi (for example, by using a serial number filter in `config.txt`).

Default: `1`

## config-txt:boot-options-secure-boot-configuration-properties-how-to-use-raspberry-pi-secure-boot:001

config.txt > Boot Options > Secure Boot configuration properties > How to use Raspberry Pi Secure Boot

How to use Raspberry Pi Secure Boot

This whitepaper describes how to implement secure boot on devices based on Raspberry Pi 4. For an overview of our approach to implementing secure boot, see the Raspberry Pi 4 Boot Security whitepaper.

The secure boot system is intended for use with custom OS images such as those generated with `rpi-image-gen` or `buildroot`. Using it with Raspberry Pi OS isn’t recommended.

The following `config.txt` properties are used to program the `secure-boot` OTP settings. These changes are irreversible and can only be programmed by using `RPIBOOT` when flashing the bootloader EEPROM image. This ensures that `secure-boot` cannot be set remotely or by accidentally inserting a stale SD card image.

For more information about enabling `secure-boot`, see the following resources:

Secure Boot readme and the Secure Boot tutorial in the USBBOOT repo.

Secure Boot Chain of Trust.

Secure Boot Provisioner (`rpi-sb-provisioner`).

## config-txt:boot-options-secure-boot-configuration-properties-program-pubkey:001

config.txt > Boot Options > Secure Boot configuration properties > program_pubkey

If this property is set to `1` then `recovery.bin` will write the hash of the public key in the EEPROM image to OTP. When set, the bootloader rejects EEPROM images signed with different RSA keys or unsigned images.

Default: `0`

## config-txt:boot-options-secure-boot-configuration-properties-revoke-devkey:001

config.txt > Boot Options > Secure Boot configuration properties > revoke_devkey

Raspberry Pi 4 only.

If this property is set to `1` then `recovery.bin` will write a value to OTP that prevents the ROM from loading old versions of the second stage bootloader which do not support `secure-boot`. This prevents `secure-boot` from being turned off by reverting to an older release of the bootloader. Therefore, this property must be set if `secure-boot` is enabled on production devices.

This property is automatically set by `recovery.bin` release version `2025/05/16` and later if `program_pubkey=1`.

Default: `0`

## config-txt:boot-options-secure-boot-configuration-properties-program-rpiboot-gpio:001

config.txt > Boot Options > Secure Boot configuration properties > program_rpiboot_gpio

Raspberry Pi 4B and Raspberry Pi 400 only.

Compute Module 4 and 4S have a dedicated `nRPIBOOT` jumper to select `RPIBOOT` mode. Raspberry Pi 4B and Raspberry Pi 400 lack a dedicated `nRPIBOOT` jumper so one of the following GPIOs must be selected for use as `nRPIBOOT`.

`2`

`4`

`5`

`6`

`7`

`8`

You can use the GPIO as a general-purpose I/O pin after the OS has started. However, you should verify that this GPIO configuration does not conflict with any HATs which might pull the GPIO low during boot.

Although `secure-boot` requires this property to be set on Raspberry Pi 4B and Raspberry Pi 400, it does not depend on `secure-boot`. For example, `RPIBOOT` can be useful for automated testing.

## config-txt:boot-options-secure-boot-configuration-properties-program-rpiboot-gpio:002

config.txt > Boot Options > Secure Boot configuration properties > program_rpiboot_gpio

For safety, this OTP value can only be programmed by using `RPIBOOT`. As a result, you must first clear the bootloader EEPROM using `erase_eeprom`. The blank EEPROM causes the ROM to failover to `RPIBOOT` mode, which then allows this option to be set.

Default:

## config-txt:boot-options-secure-boot-configuration-properties-program-jtag-lock:001

config.txt > Boot Options > Secure Boot configuration properties > program_jtag_lock

If this property is set to `1` then `recovery.bin` will program an OTP value that prevents VideoCore JTAG from being used. This option requires that `program_pubkey` and `revoke_devkey` are also set. This option can prevent failure analysis, and should only be set after the device has been fully tested.

Default: `0`

## config-txt:conditional-filters:001

config.txt > Conditional filters

When a single SD card (or card image) is being used with one Raspberry Pi and one monitor, it is easy to set `config.txt` as required for that specific combination and keep it that way, amending it only when something changes.

However, if one Raspberry Pi is swapped between different monitors, or if the SD card (or card image) is being swapped between multiple boards, a single set of settings might no longer be sufficient. Conditional filters allow you to define certain sections of the config file to be used only in specific cases, allowing a single `config.txt` to create different configurations when read by different hardware.

## config-txt:conditional-filters-the-all-filter:001

config.txt > Conditional filters > The [all] filter

The `[all]` filter is the most basic filter. It resets all previously set filters and allows any settings listed below it to be applied to all hardware. It is usually a good idea to add an `[all]` filter at the end of groups of filtered settings to avoid unintentionally combining filters (see below).

## config-txt:conditional-filters-model-filters:001

config.txt > Conditional filters > Model filters

The conditional model filters apply according to the following table.

Filter | Applicable models
`[pi1]` | 1A, 1B, 1A+, 1B+, Compute Module 1

Filter | Applicable models
`[pi2]` | 2B (BCM2836- or BCM2837-based)

Filter | Applicable models
`[pi3]` | 3B, 3B+, 3A+, Compute Module 3, Compute Module 3+

Filter | Applicable models
`[pi3+]` | 3A+, 3B+ (also sees `[pi3]` contents)

Filter | Applicable models
`[pi4]` | 4B, 400, Compute Module 4, Compute Module 4S

Filter | Applicable models
`[pi5]` | 5, 500, 500+, Compute Module 5

Filter | Applicable models
`[pi400]` | 400 (also sees `[pi4]` contents)

Filter | Applicable models
`[pi500]` | 500/500+ (also sees `[pi5]` contents)

Filter | Applicable models
`[cm0]` | Compute Module 0 (also sees `[pi02]` contents)

## config-txt:conditional-filters-model-filters:002

config.txt > Conditional filters > Model filters

Filter | Applicable models
`[cm1]` | Compute Module 1 (also sees `[pi1]` contents)

Filter | Applicable models
`[cm3]` | Compute Module 3 (also sees `[pi3]` contents)

Filter | Applicable models
`[cm3+]` | Compute Module 3+ (also sees `[pi3+]` contents)

Filter | Applicable models
`[cm4]` | Compute Module 4 (also sees `[pi4]` contents)

Filter | Applicable models
`[cm4s]` | Compute Module 4S (also sees `[pi4]` contents)

Filter | Applicable models
`[cm5]` | Compute Module 5 (also sees `[pi5]` contents)

Filter | Applicable models
`[pi0]` | Zero, Zero W, Zero 2 W

Filter | Applicable models
`[pi0w]` | Zero W (also sees `[pi0]` contents)

Filter | Applicable models
`[pi02]` | Zero 2 W (also sees `[pi0w]` and `[pi0]` contents)

## config-txt:conditional-filters-model-filters:003

config.txt > Conditional filters > Model filters

Filter | Applicable models
`[board-type=Type]` | Filter by `Type` number – see Raspberry Pi Revision Codes. For example, `[board-type=0x14]` matches CM4.

These are particularly useful for defining different `kernel`, `initramfs`, and `cmdline` settings, as the Raspberry Pi 1 and Raspberry Pi 2 require different kernels. They can also be useful to define different overclocking settings, as the Raspberry Pi 1 and Raspberry Pi 2 have different default speeds. For example, to define separate `initramfs` images for each:

[pi1]
initramfs initrd.img-3.18.7+ followkernel
[pi2]
initramfs initrd.img-3.18.7-v7+ followkernel
[all]

Remember to use the `[all]` filter at the end, so that any subsequent settings aren’t limited to Raspberry Pi 2 hardware only.

## config-txt:conditional-filters-model-filters:004

config.txt > Conditional filters > Model filters

Note | Some models of Raspberry Pi, including Zero, Compute Module, and Keyboard models, read settings from multiple filters. To apply a setting to only one model: apply the setting to the base model (for example, `[pi4]`), then revert the setting for all models that read the base model’s filters (for example, `[pi400]`, `[cm4]`, `[cm4s]`) use the `board-type` filter with a revision code to target a single model (for example, `[board-type=0x11]`)

## config-txt:conditional-filters-the-none-filter:001

config.txt > Conditional filters > The [none] filter

The `[none]` filter prevents any settings that follow from being applied to any hardware. Although there is nothing that you can’t do without `[none]`, it can be a useful way to keep groups of unused settings in config.txt without having to comment out every line.

# Bootloader EEPROM config.
# If PM_RSTS is partition 62 then set bootloader properties to disable
# SD high speed and show HDMI diagnostics
# Boot from partition 2 with debug option.
[partition=62]
# Only high (>31) partition can be remapped.
PARTITION=2
SD_QUIRKS=0x1
HDMI_DELAY=0

Example `config.txt` – (currently, Raspberry Pi 5 onwards)

# config.txt – If the original requested partition number in PM_RSTS was a
# special number then use an alternate cmdline.txt
[partition=62]
cmdline=cmdline-recovery.txt

## config-txt:conditional-filters-the-none-filter:002

config.txt > Conditional filters > The [none] filter

The raw value of the `PM_RSTS` register at bootup is available through `/proc/device-tree/chosen/bootloader/rsts` and the final partition number used for booting is available through `/proc/device-tree/chosen/bootloader/partition`. These are big-endian binary values.

## config-txt:conditional-filters-the-expression-filter:001

config.txt > Conditional filters > The expression filter

The expression filter provides support for comparing unsigned integer "boot variables" to constants using a simple set of operators. It is intended to support OTA update mechanisms, debug and test.

The "boot variables" are `boot_arg1`, `cust_otpN`, `bootvar0`, `boot_count`, `boot_partition` and `partition`.

Boot variables are always lower case.

Integer constants can either be written as decimal or as hex.

Expression conditional filters have no side-effects, for example, no assignment operators.

As with other filter types the expression filter cannot be nested.

Use the `[all]` filter to reset expressions and all other conditional filter types.

Syntax:

# ARG is a boot-variable
# VALUE and MASK are unsigned integer constants
[ARG=VALUE]      # selected if (ARG == VALUE)
[ARG&MASK]       # selected if ((ARG & VALUE) != 0)
[ARG&MASK=VALUE] # selected if ((ARG & MASK) == VALUE)
[ARG<VALUE]      # selected if (ARG < VALUE)
[ARG>VALUE]      # selected if (ARG > VALUE)

## config-txt:conditional-filters-the-expression-filter-boot-arg1:001

config.txt > Conditional filters > The expression filter > boot_arg1

Raspberry Pi 5 and newer devices only.

The `boot_arg1` variable is a 32-bit user defined value which is stored in a reset-safe register allowing parameters to be passed across a reboot.

Setting `boot_arg1` to 42 in `config.txt`:

set_reboot_arg1=42

The `set_reboot_arg1` property sets the value for the next boot. It does not change the current value as seen by the config parser.

Setting `boot_arg1` to 42 by using `vcmailbox``:

sudo vcmailbox 0x0003808c 8 8 1 42

Reading `boot_arg1` by using `vcmailbox``:

sudo vcmailbox 0x0003008c 8 8 1 0
# Example output – boot_arg1 is 42
# 0x00000020 0x80000000 0x0003008c 0x00000008 0x80000008 0x00000001 0x0000002a 0x0000000

## config-txt:conditional-filters-the-expression-filter-boot-arg1:002

config.txt > Conditional filters > The expression filter > boot_arg1

The value of the `boot_arg1` variable when the OS was started can be read from device-tree at `/proc/device-tree/chosen/bootloader/arg1`

## config-txt:conditional-filters-the-expression-filter-cust-otpn:001

config.txt > Conditional filters > The expression filter > cust_otpN

The `cust_otpN` boot variable, where `N` is in the range 0–7, corresponds to the eight customer OTP rows. This enables you to select different configurations based on persistent values stored in customer OTP.

This example `config.txt` snippet changes the `cmdline` file only when bit 0 of the customer OTP row 0 is set:

[cust_otp0&0x1]
cmdline=cmdline_product1.txt

For more information about programming customer OTP rows, see Write and read customer OTP values.

## config-txt:conditional-filters-the-expression-filter-bootvar0:001

config.txt > Conditional filters > The expression filter > bootvar0

Raspberry Pi 4 and newer devices only.

The `bootvar0` variable is a 32-bit user-defined value that is set through `rpi-eeprom-config`, and then can be used as a conditional variable in `config.txt`.

For example, setting `bootvar0` to 42 in `rpi-eeprom-config`:

BOOTVAR0=42

Using `bootvar0` conditionally in `config.txt`:

[bootvar0=42]
arm_freq=1000

This allows a common image (that is, with the same `config.txt` file) to support different configurations based on the persistent `rpi-eeprom-config` settings.

## config-txt:conditional-filters-the-expression-filter-boot-count:001

config.txt > Conditional filters > The expression filter > boot_count

Raspberry Pi 5 and newer devices only.

The `boot_count` variable is an 8-bit value stored in a reset-safe register that is incremented at boot (wrapping back to zero at 256). It is cleared if power is disconnected.

To read `boot_count` by using `vcmailbox`:

sudo vcmailbox 0x0003008d 4 4 0
# Example - boot count is 3
# 0x0000001c 0x80000000 0x0003008d 0x00000004 0x80000004 0x00000003 0x00000000

Setting/clearing `boot_count` by using `vcmailbox`:

# Clear boot_count by setting it to zero.
sudo vcmailbox 0x0003808d 4 4 0

The value of `boot_count` when the OS was started can be read from device-tree at `/proc/device-tree/chosen/bootloader/count`

## config-txt:conditional-filters-the-expression-filter-boot-partition:001

config.txt > Conditional filters > The expression filter > boot_partition

The `boot_partition` variable can be used to select alternate OS files (for example, `cmdline.txt`) to be loaded, depending on which partition `config.txt` was loaded from after processing autoboot.txt. This is intended for use with an `A/B` boot-system with `autoboot.txt` where it is desirable to be able to have identical files installed to the boot partition for both the `A` and `B` images.

The value of the `boot_partition` can be different to the requested `partition` variable if it was overridden by setting `boot_partition` in autoboot.txt or if the specified partition was not bootable and PARTITION_WALK was enabled in the EEPROM config.

Example `config.txt` – select the matching root filesystem for the `A/B` boot file-system:

## config-txt:conditional-filters-the-expression-filter-boot-partition:002

config.txt > Conditional filters > The expression filter > boot_partition

# Use different cmdline files to point to different root filesystems based on which partition the system booted from.
[boot_partition=1]
cmdline=cmdline_rootfs_a.txt  # Points to root filesystem A

[boot_partition=2]
cmdline=cmdline_rootfs_b.txt  # Points to root filesystem B

The value of `boot_partition` – the partition used to boot the OS – can be read from device-tree at `/proc/device-tree/chosen/bootloader/partition`

## config-txt:conditional-filters-the-expression-filter-partition:001

config.txt > Conditional filters > The expression filter > partition

The `partition` variable can be used to select alternate boot flows according to the requested partition number (`sudo reboot N`) or through direct usage of the `PM_RSTS` watchdog register.

## config-txt:conditional-filters-the-tryboot-filter:001

config.txt > Conditional filters > The [tryboot] filter

This filter succeeds if the `tryboot` reboot flag was set.

It is intended for use in autoboot.txt to select a different `boot_partition` in `tryboot` mode for fail-safe OS updates.

The value of `tryboot` at the start of boot can be read from device-tree at `/proc/device-tree/chosen/bootloader/tryboot`

## config-txt:conditional-filters-the-edid-filter:001

config.txt > Conditional filters > The [EDID=*] filter

When switching between multiple monitors while using a single SD card in your Raspberry Pi, and where a blank config isn’t sufficient to automatically select the desired resolution for each one, this allows specific settings to be chosen based on the monitors' EDID names.

To view the EDID name of an attached monitor, you need to follow a few steps. Run the following command to see which output devices you have on your Raspberry Pi:

$ ls -1 /sys/class/drm/card?-HDMI-A-?/edid

On a Raspberry Pi 4, this will print something like:

/sys/class/drm/card1-HDMI-A-1/edid
/sys/class/drm/card1-HDMI-A-2/edid

You then need to run `edid-decode` against each of these filenames, for example:

$ edid-decode /sys/class/drm/card1-HDMI-A-1/edid

## config-txt:conditional-filters-the-edid-filter:002

config.txt > Conditional filters > The [EDID=*] filter

If there’s no monitor connected to that particular output device, it’ll tell you the EDID was empty; otherwise it will serve you lots of information about your monitor’s capabilities. You need to look for the lines specifying the `Manufacturer` and the `Display Product Name`. The "EDID name" is then `<Manufacturer>-<Display Product Name>`, with any spaces in either string replaced by underscores. For example, if your `edid-decode` output included:

....
  Vendor & Product Identification:
    Manufacturer: DEL
....
    Display Product Name: 'DELL U2422H'
....

The EDID name for this monitor would be `DEL-DELL_U2422H`.

You can then use this as a conditional-filter to specify settings that only apply when this particular monitor is connected:

[EDID=DEL-DELL_U2422H]
cmdline=cmdline_U2422H.txt
[all]

## config-txt:conditional-filters-the-edid-filter:003

config.txt > Conditional filters > The [EDID=*] filter

These settings apply only at boot. The monitor must be connected at boot time, and the Raspberry Pi must be able to read its EDID information to find the correct name. Hotplugging a different monitor into the Raspberry Pi after boot will not select different settings.

On the Raspberry Pi 4, if both HDMI ports are in use, then the EDID filter will be checked against both of them, and configuration from all matching conditional filters will be applied.

Note | This setting is not available on Raspberry Pi 5.

## config-txt:conditional-filters-the-serial-number-filter:001

config.txt > Conditional filters > The serial number filter

Sometimes settings should only be applied to a single specific Raspberry Pi, even if you swap the SD card to a different one. Examples include licence keys and overclocking settings (although the licence keys already support SD card swapping in a different way). You can also use this to select different display settings, even if the EDID identification above is not possible, provided that you don’t swap monitors between your Raspberry Pi devices. For example, if your monitor doesn’t supply a usable EDID name, or if you are using composite output (from which EDID cannot be read).

To view the serial number of your Raspberry Pi, run the following command:

$ cat /proc/cpuinfo

A 16-digit hex value is displayed near the bottom of the output. The serial number of your Raspberry Pi is the last eight hex-digits. For example, if you see:

Serial          : 0000000012345678

The serial number is `12345678`.

Note | On some Raspberry Pi models, the first 8 hex-digits contain values other than `0`. Even in this case, only use the last eight hex-digits as the serial number.

## config-txt:conditional-filters-the-serial-number-filter:002

config.txt > Conditional filters > The serial number filter

You can define settings that will only be applied to this specific Raspberry Pi:

[0x12345678]
# settings here apply only to the Raspberry Pi with this serial

[all]
# settings here apply to all hardware

## config-txt:conditional-filters-the-gpio-filter:001

config.txt > Conditional filters > The GPIO filter

You can also filter depending on the state of a GPIO. For example:

[gpio4=1]
# Settings here apply if GPIO 4 is high

[gpio2=0]
# Settings here apply if GPIO 2 is low

[all]
# settings here apply to all hardware

## config-txt:conditional-filters-combine-conditional-filters:001

config.txt > Conditional filters > Combine conditional filters

Filters of the same type replace each other, so `[pi2]` overrides `[pi1]`, because it is not possible for both to be true at once.

Filters of different types can be combined by listing them one after the other, for example:

# settings here apply to all hardware

[EDID=VSC-TD2220]
# settings here apply only if monitor VSC-TD2220 is connected

[pi2]
# settings here apply only if monitor VSC-TD2220 is connected *and* on a Raspberry Pi 2

[all]
# settings here apply to all hardware

Use the `[all]` filter to reset all previous filters and avoid unintentionally combining different filter types.

## config-txt:camera-settings-disable-camera-led:001

config.txt > Camera settings > disable_camera_led

Setting `disable_camera_led` to `1` prevents the red camera LED from turning on when recording video or taking a still picture. This is useful for preventing reflections, for example when the camera is facing a window.

## config-txt:camera-settings-awb-auto-is-greyworld:001

config.txt > Camera settings > awb_auto_is_greyworld

Setting `awb_auto_is_greyworld` to `1` allows libraries or applications that do not support the greyworld option internally to capture valid images and videos with NoIR cameras. It switches auto awb mode to use the greyworld algorithm. This should only be needed for NoIR cameras, or when the High Quality camera has had its IR filter removed.

