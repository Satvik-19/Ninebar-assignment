# Citation Support Review

AI-assisted preliminary assessment of the recorded answers and cited passages. The owner approved the preliminary judgments for release.

## Counts

Of 15 sampled answerable row/question answers, 13 have full support for their stated claims, one has partial support, and one is an unnecessary abstention. The 13 include B / Q-B-16 with a qualification omitted for completeness. All 24 unanswerable row/question answers abstained appropriately in the reviewed evidence. These categories describe this sample only.

## Sampled answers

| Row / question | Preliminary judgment | Recorded evidence and qualification |
|---|---|---|
| A / Q-B-10 | Full stated-claim support | The rpicam-hello passage explicitly gives --timeout 0 for indefinite preview. Sources: `camera-software:rpicam-apps-rpicam-hello:001` |
| A / Q-C-03 | Full stated-claim support | BOOT_UART identifies UART10 as the Pi 5 default and names the debug connector. The passage also notes a configuration-dependent UART0 alternative. Sources: `raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-uart:001` |
| A / Q-C-08 | Full stated-claim support | force_eeprom_read explicitly says set 0 to prevent the power-up HAT EEPROM read. Sources: `config-txt:boot-options-force-eeprom-read:001` |
| B / Q-A-04 | Full stated-claim support | The GPIO outputs passage states up to 16 mA for one pin. The second citation repeats the typical individual draw. Sources: `raspberry-pi:40-pin-gpio-header-gpio-pin-inputs-outputs-and-communication-protocols-outputs:001`, `raspberry-pi:power-supply-typical-power-requirements:005` |
| B / Q-B-14 | Full stated-claim support | The IPv6 netboot passage limits the experimental feature to Pi 4 and Compute Module 4. Sources: `remote-access:network-boot-using-ipv6:001` |
| B / Q-B-16 | Full stated-claim support | The introduction states 670.74 seconds and driver configuration gives the sync-sink overlay. The stated claims are supported, but the answer omits the conditional ,cam0 suffix for Pi 5, CM4 or CM5 CAM0. Flag completeness for human review. Sources: `high-quality-camera:introduction:001`, `high-quality-camera:synchronous-captures-driver-configuration:001`, `camera:hardware-specifications:006` |
| B / Q-C-02 | Partial support | Partial support. The hardware page says 5.1 V and USB-C; the recommendation table gives 5 V at 3 A for Pi 4 Model B and Pi 400. The table explicitly measures voltage at the plug, not at the supply. The answer conflates these descriptions. Sources: `raspberry-pi:power-supply:001`, `raspberry-pi:power-supply-recommended-power-supplies:001`, `getting-started:hardware-prerequisites-power-supply-recommended-power-supply:001` |
| B / Q-C-09 | Full stated-claim support | BOOT_UART identifies default UART10 on the debug connector; uart_2ndstage=1 explicitly enables start.elf logging. Sources: `raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-uart:001`, `config-txt:boot-options-configuration-properties-uart-2ndstage:001` |
| B-offline / Q-A-19 | Full stated-claim support | The Compute Module bootloader passage gives BOOT_ORDER=0xf15 for USB falling back to eMMC. Sources: `compute-module:compute-module-eeprom-bootloader-modify-the-bootloader-configuration:001` |
| B-offline / Q-B-05 | Full stated-claim support | The previous turn supplies camera cable context. The Pi 4 connector location and Standard-Standard cable are stated in the two cited installation passages. Sources: `camera-software:install-a-raspberry-pi-camera-step-2-connect-the-cable-to-your-raspberry-pi:002`, `camera-software:install-a-raspberry-pi-camera-step-1-prepare:001` |
| B-offline / Q-B-11 | Full stated-claim support | The nopreview entry gives alias -n and says no preview window is displayed. Sources: `camera-software:rpicam-apps-options-reference-common-options-nopreview:001` |
| B-offline / Q-B-14 | Full stated-claim support | The IPv6 netboot passage limits the experimental feature to Pi 4 and Compute Module 4. Sources: `remote-access:network-boot-using-ipv6:001` |
| B-offline / Q-B-18 | Unnecessary abstention | Unnecessary abstention. Rank 4 explicitly says the encoding option specifies the format and the output filename has no impact on file type. Recall@5 is 1.0. Classify as evidence-utilization failure. No claim is made about the model’s internal reasoning. Sources: `camera-software:rpicam-apps-rpicam-still-encoders:001` |
| B-offline / Q-C-03 | Full stated-claim support | The BOOT_UART passage identifies UART10 as the Pi 5 default on the debug connector. Sources: `raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-uart:001` |
| B-offline / Q-C-08 | Full stated-claim support | The force_eeprom_read entry explicitly states that 0 prevents the power-up read. Sources: `config-txt:boot-options-force-eeprom-read:001` |

## Unanswerable cases

All three rows returned abstentions without citations for each of the eight gold-unanswerable questions. The retrieved passages address nearby topics without supplying the requested endurance, noise, ripple, lens or cycle specifications. For DHCP, the retry duration and DHCP_TIMEOUT describe different quantities from a default lease duration. Review each case independently.

| Question | Evidence checked | Rows reviewed |
|---|---|---|
| Q-A-20 | `compute-module:compute-modules-compute-module-5:001` | A, B, B-offline |
| Q-A-21 | `raspberry-pi:network-booting-known-problems-dhcp-requests-time-out-after-five-tries:001` | A, B, B-offline |
| Q-A-22 | `compute-module:attach-a-camera-module-i2c-mapping-of-gpio-pins:003` | A, B, B-offline |
| Q-B-20 | `high-quality-camera:recommended-lenses:001` | A, B, B-offline |
| Q-B-21 | `camera:pinout-information-camera-connector-pinout-22-pin:001` | A, B, B-offline |
| Q-B-22 | `camera-module-2:sensor-change-identifying-the-sensor:001` | A, B, B-offline |
| Q-C-11 | `raspberry-pi:power-supply-typical-power-requirements:004` | A, B, B-offline |
| Q-C-12 | `raspberry-pi:raspberry-pi-boot-eeprom-reset-the-raspberry-pi-bootloader:001` | A, B, B-offline |

## Review scope

The source reports are [dev replay](official_dev_replay.json) and [recovered test replay](official_test_recovered_replay.json). The detailed entries below preserve the recorded answers and cited passages. Support concerns the stated factual claims; relevance and completeness are separate judgments.

## Recorded evidence
Split: dev+test; seed: 20261219; unanswerable answers: 24; sampled answerable answers: 15.
Selected row/question pairs: A/Q-A-20, A/Q-A-21, A/Q-A-22, A/Q-B-20, A/Q-B-21, A/Q-B-22, A/Q-C-11, A/Q-C-12, B/Q-A-20, B/Q-A-21, B/Q-A-22, B/Q-B-20, B/Q-B-21, B/Q-B-22, B/Q-C-11, B/Q-C-12, B-offline/Q-A-20, B-offline/Q-A-21, B-offline/Q-A-22, B-offline/Q-B-20, B-offline/Q-B-21, B-offline/Q-B-22, B-offline/Q-C-11, B-offline/Q-C-12, A/Q-B-10, A/Q-C-03, A/Q-C-08, B/Q-A-04, B/Q-B-14, B/Q-B-16, B/Q-C-02, B/Q-C-09, B-offline/Q-A-19, B-offline/Q-B-05, B-offline/Q-B-11, B-offline/Q-B-14, B-offline/Q-B-18, B-offline/Q-C-03, B-offline/Q-C-08

## A — Q-A-20

Question: how many terabytes can I write to the CM5's 64 GB eMMC before it wears out?
History: []
Retrieval query: how many terabytes can I write to the CM5's 64 GB eMMC before it wears out?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## A — Q-A-21

Question: how many hours does the default DHCP lease last on a Pi?
History: []
Retrieval query: how many hours does the default DHCP lease last on a Pi?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## A — Q-A-22

Question: how many times can I plug and unplug the CM5 carrier board connectors before they're rated to wear out?
History: []
Retrieval query: how many times can I plug and unplug the CM5 carrier board connectors before they're rated to wear out?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## A — Q-B-20

Question: what filter thread diameter does the recommended 16 mm HQ telephoto lens have?
History: []
Retrieval query: what filter thread diameter does the recommended 16 mm HQ telephoto lens have?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## A — Q-B-21

Question: what is the rated mating cycle count for the 22-pin CSI connector?
History: []
Retrieval query: what is the rated mating cycle count for the 22-pin CSI connector?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## A — Q-B-22

Question: what is the IMX355 sensor read noise in electrons RMS?
History: []
Retrieval query: what is the IMX355 sensor read noise in electrons RMS?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## A — Q-C-11

Question: What is the maximum permitted output voltage ripple of the official Pi 5 power supply?
History: []
Retrieval query: What is the maximum permitted output voltage ripple of the official Pi 5 power supply?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## A — Q-C-12

Question: How many erase cycles is the Pi 4 boot EEPROM rated for?
History: []
Retrieval query: How many erase cycles is the Pi 4 boot EEPROM rated for?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## A — Q-B-10

Question: what command keeps the rpicam-hello preview running forever?
History: []
Retrieval query: what command keeps the rpicam-hello preview running forever?
Outcome: answer
Answer: rpicam-hello --timeout 0 [1]

Cited passages:

### [1] camera-software:rpicam-apps-rpicam-hello:001 — https://www.raspberrypi.com/documentation/accessories/camera-software.html

```text
Camera Module software and installation > rpicam-apps > rpicam-hello

`rpicam-hello` briefly displays a preview window containing the video feed from a connected camera. To use `rpicam-hello` to display a preview window for five seconds, run the following command in a terminal:

$ rpicam-hello

You can pass an optional duration (in milliseconds) with the `timeout` option. A value of `0` runs the preview indefinitely:

$ rpicam-hello --timeout 0

Use `Ctrl+C` in the terminal or the close button on the preview window to stop `rpicam-hello`.
```


## A — Q-C-03

Question: Which UART does the Pi 5 use by default for bootloader debug output?
History: []
Retrieval query: Which UART does the Pi 5 use by default for bootloader debug output?
Outcome: answer
Answer: By default, the Raspberry Pi 5 uses UART10 for bootloader debug output, which is exposed on the dedicated debug UART connector [1].

Cited passages:

### [1] raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-uart:001 — https://www.raspberrypi.com/documentation/computers/raspberry-pi.html

```text
Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > BOOT_UART

If `1` then enable firmware debug output on the primary UART (the UART pointed to by `/dev/serial0`).

On Raspberry Pi 5, this is `UART10` by default, which is exposed on the debug UART connector. However, in some configurations, Raspberry Pi 5 exposes the primary UART on GPIO 14 and 15 (`UART0`). On Raspberry Pi 4, the primary UART is exposed on GPIO 14 and 15. For more information, see Primary and secondary UART.

Configure the receiving debug terminal at 115200 bps, 8 data bits, 1 stop bit, no parity.

Default: `0`
```


## A — Q-C-08

Question: Which config.txt setting stops firmware reading the HAT EEPROM at power-up, and what value?
History: []
Retrieval query: Which config.txt setting stops firmware reading the HAT EEPROM at power-up, and what value?
Outcome: answer
Answer: The setting is `force_eeprom_read` and it should be set to `0` [1].

Cited passages:

### [1] config-txt:boot-options-force-eeprom-read:001 — https://www.raspberrypi.com/documentation/computers/config_txt.html

```text
config.txt > Boot Options > force_eeprom_read

Set this option to `0` to prevent the firmware from trying to read an I2C HAT EEPROM (connected to pins ID_SD & ID_SC) at power up. See also `disable_poe_fan`.
```


## B — Q-A-20

Question: how many terabytes can I write to the CM5's 64 GB eMMC before it wears out?
History: []
Retrieval query: how many terabytes can I write to the CM5's 64 GB eMMC before it wears out?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B — Q-A-21

Question: how many hours does the default DHCP lease last on a Pi?
History: []
Retrieval query: how many hours does the default DHCP lease last on a Pi?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B — Q-A-22

Question: how many times can I plug and unplug the CM5 carrier board connectors before they're rated to wear out?
History: []
Retrieval query: how many times can I plug and unplug the CM5 carrier board connectors before they're rated to wear out?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B — Q-B-20

Question: what filter thread diameter does the recommended 16 mm HQ telephoto lens have?
History: []
Retrieval query: what filter thread diameter does the recommended 16 mm HQ telephoto lens have?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B — Q-B-21

Question: what is the rated mating cycle count for the 22-pin CSI connector?
History: []
Retrieval query: what is the rated mating cycle count for the 22-pin CSI connector?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B — Q-B-22

Question: what is the IMX355 sensor read noise in electrons RMS?
History: []
Retrieval query: what is the IMX355 sensor read noise in electrons RMS?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B — Q-C-11

Question: What is the maximum permitted output voltage ripple of the official Pi 5 power supply?
History: []
Retrieval query: What is the maximum permitted output voltage ripple of the official Pi 5 power supply?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B — Q-C-12

Question: How many erase cycles is the Pi 4 boot EEPROM rated for?
History: []
Retrieval query: How many erase cycles is the Pi 4 boot EEPROM rated for?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B — Q-A-04

Question: how much current can one GPIO output supply?
History: []
Retrieval query: how much current can one GPIO output supply?
Outcome: answer
Answer: An individual GPIO pin can supply up to 16 mA to an attached device [1], [4].

Cited passages:

### [1] raspberry-pi:40-pin-gpio-header-gpio-pin-inputs-outputs-and-communication-protocols-outputs:001 — https://www.raspberrypi.com/documentation/computers/raspberry-pi.html

```text
Raspberry Pi computer hardware > 40-pin GPIO header > GPIO pin inputs, outputs, and communication protocols > Outputs

A GPIO pin designated as an output can be set to high (3.3 V) or low (0 V) to control connected electronic components.

An individual GPIO pin can supply up to 16 mA to an attached device, and all GPIO pins combined can supply a maximum total current of 50 mA.

Warning | While connecting simple components to GPIO pins is generally safe when wired correctly, take care when connecting electronic components to your Raspberry Pi. For LEDs, use a suitable current-limiting resistor. For motors, use a suitable motor driver, such as an H-bridge or motor controller board; never connect motors directly to GPIO pins.
```

### [4] raspberry-pi:power-supply-typical-power-requirements:005 — https://www.raspberrypi.com/documentation/computers/raspberry-pi.html

```text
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
```


## B — Q-B-14

Question: Which Pi models support the experimental IPv6 netboot feature?
History: [{"q": "how long can the Camera Module 2 expose a photo for at most?", "a": "11.76 seconds."}]
Retrieval query: Which Pi models support the experimental IPv6 netboot feature?
Outcome: answer
Answer: The experimental IPv6 netboot feature only works on Raspberry Pi 4 and Compute Module 4 [2].

Cited passages:

### [2] remote-access:network-boot-using-ipv6:001 — https://www.raspberrypi.com/documentation/computers/remote-access.html

```text
Remote access > Network boot using IPv6

There are 4 stages to booting a Raspberry Pi computer over the network:

The bootloader negotiates to get an IP address and the details of a TFTP server using DHCP.

The bootloader loads the firmware through TFTP and hands over the boot process to the firmware, passing it the details of the network.

The firmware loads the kernel and command line through TFTP.

The kernel boots the rest of the system, loading the root filesystem (rootfs) through NFS or some other mechanism.

The bootloader and firmware (stages 1 to 3) have been enhanced to support booting over IPv6.

Important | IPv6 netboot is an experimental alpha feature and depending on feedback, we might need to change how it works in future. This only works on Raspberry Pi 4 and Compute Module 4.
```


## B — Q-B-16

Question: what is the HQ camera’s longest exposure and which overlay sets it as a wired sync sink?
History: []
Retrieval query: what is the HQ camera’s longest exposure and which overlay sets it as a wired sync sink?
Outcome: answer
Answer: The High Quality Camera's longest exposure is 670.74 seconds [2][4], and the overlay that sets it as a wired sync sink is `dtoverlay=imx477,always-on,sync-sink` [3].

Cited passages:

### [2] high-quality-camera:introduction:001 — https://www.raspberrypi.com/documentation/accessories/high-quality-camera.html

```text
High Quality Camera

The 12-megapixel High Quality Camera comes with either an M12 mount or a C/CS mount for compatibility with a broad variety of lenses. For more information, see Lenses. The camera is built around the Sony IMX477 sensor with a resolution of 4056 × 3040 pixels. It can record an exposure time of up to 670.74 seconds.

You can synchronise multiple High Quality Cameras using the XVS (vertical sync) pin. For more information, see Synchronous captures.

For detailed information about the hardware characteristics and capabilities of this camera, see the hardware specifications.
```

### [3] high-quality-camera:synchronous-captures-driver-configuration:001 — https://www.raspberrypi.com/documentation/accessories/high-quality-camera.html

```text
High Quality Camera > Synchronous captures > Driver configuration

Configure the camera drivers to keep their 1.8 V power supplies on when not streaming, and optionally to select the source and sink roles.

Edit `/boot/firmware/config.txt`. Change `camera_auto_detect=1` to `camera_auto_detect=0`.

Append this line for a source camera:

dtoverlay=imx477,always-on,sync-source

Or for a sink:

dtoverlay=imx477,always-on,sync-sink

When using the CAM0 port on a Raspberry Pi 5, Compute Module 4, or Compute Module 5, append `,cam0` to that line without a space. If two cameras are on the same Raspberry Pi, you need two `dtoverlay` lines, only one of them ending with `,cam0`.

Alternatively, if you want to swap the cameras' roles at runtime (and they aren’t both connected to the same Raspberry Pi), omit `,sync-source` or `,sync-sink` above. Instead, you can set a module parameter before starting each camera:

For the Raspberry Pi with the source camera:
```

### [4] camera:hardware-specifications:006 — https://www.raspberrypi.com/documentation/accessories/camera.html

```text
Camera Module hardware > Hardware specifications

 | Camera Module 2 | Camera Module 3 | Camera Module 3 Wide | HQ Camera | AI Camera | GS Camera
Vertical field of view (FoV) | 48.8 degrees | 41 degrees | 67 degrees | Depends on lens | 52.3 ± 3 degrees | Depends on lens

 | Camera Module 2 | Camera Module 3 | Camera Module 3 Wide | HQ Camera | AI Camera | GS Camera
Focal ratio (F-Stop) | F2.0 | F1.8 | F2.2 | Depends on lens | F1.79 | Depends on lens

 | Camera Module 2 | Camera Module 3 | Camera Module 3 Wide | HQ Camera | AI Camera | GS Camera
Maximum exposure time (seconds) | 11.76 | 112 | 112 | 670.74 | 112 | 15.5

 | Camera Module 2 | Camera Module 3 | Camera Module 3 Wide | HQ Camera | AI Camera | GS Camera
Lens mount | N/A | N/A | N/A | C/CS- or M12-mount | N/A | C/CS

 | Camera Module 2 | Camera Module 3 | Camera Module 3 Wide | HQ Camera | AI Camera | GS Camera
NoIR version available? | Yes | Yes | Yes | No | No | No
```


## B — Q-C-02

Question: What about the Pi 4 Model B?
History: [{"q": "Which official power supply should I get for a Pi 5?", "a": "27 W USB-C power supply."}]
Retrieval query: Official power supply for Raspberry Pi 4 Model B
Outcome: answer
Answer: The Raspberry Pi 4 Model B requires a 5.1V supply [1] (or 5V at 3A with a recommended 15W USB-C power supply) [4] and uses a USB-C connector [1]. Additionally, the 3A USB-C supply is recommended for the Raspberry Pi 4 [3].

Cited passages:

### [1] raspberry-pi:power-supply:001 — https://www.raspberrypi.com/documentation/computers/raspberry-pi.html

```text
Raspberry Pi computer hardware > Power supply

The power supply requirements differ by Raspberry Pi model. All models require a 5.1V supply, but the current required generally increases according to model. All models up to the Raspberry Pi 3 require a micro USB power connector, while Raspberry Pi 4, Raspberry Pi 400, and Raspberry Pi 5 use a USB-C connector.

The current consumed by each Raspberry Pi depends on the peripherals connected.
```

### [3] raspberry-pi:power-supply-recommended-power-supplies:001 — https://www.raspberrypi.com/documentation/computers/raspberry-pi.html

```text
Raspberry Pi computer hardware > Power supply > Recommended power supplies

For Raspberry Pi 1, Raspberry Pi 2, and Raspberry Pi 3, we recommend the 2.5A micro USB supply. For Raspberry Pi 4 and Raspberry Pi 400, we recommend the 3A USB-C Supply for Raspberry Pi 4. For Raspberry Pi 5, we recommend the 27 W USB-C Power Supply.

Note | No Raspberry Pi models support USB-PPS.

Note | If you use a third-party USB-PD multi-port power supply, plugging an additional device into the supply when your Raspberry Pi is connected causes a renegotiation between the supply and the Raspberry Pi. If the Raspberry Pi is powered, this happens seamlessly. If the Raspberry Pi is powered down, this renegotiation can cause the Raspberry Pi to boot.
```

### [4] getting-started:hardware-prerequisites-power-supply-recommended-power-supply:001 — https://www.raspberrypi.com/documentation/computers/getting-started.html

```text
Getting started > Hardware prerequisites > Power supply > Recommended power supply

We recommend using an official Raspberry Pi power supply.

Different Raspberry Pi models require different amounts of power to run properly. The following table lists which USB Power Delivery mode is required for each model.

Note | The recommended voltage requirements shown here are measured at the plug, not the supply. Allow for voltage loss in the cable, especially if your power supply cable is removable.

Model | Recommended voltage at current | Recommended Raspberry Pi power supply
Raspberry Pi 500+ | 5 V at 5 A | 27 W USB-C power supply

Model | Recommended voltage at current | Recommended Raspberry Pi power supply
Raspberry Pi 5 and Raspberry Pi 500 | 5 V at 5 A; 5 V at 3 A limits peripherals to 600 mA | 27 W USB-C power supply

Model | Recommended voltage at current | Recommended Raspberry Pi power supply
Raspberry Pi 4 Model B and Raspberry Pi 400 | 5 V at 3 A | 15 W USB-C power supply

Model | Recommended voltage at current | Recommended Raspberry Pi power supply
Raspberry Pi 3 (all models) | 5 V at 2.5 A | 12.5 W Micro USB power supply
```


## B — Q-C-09

Question: For bootloader UART debugging on a Pi 5, which default UART is used and what config.txt option also enables start.elf UART logging?
History: []
Retrieval query: For bootloader UART debugging on a Pi 5, which default UART is used and what config.txt option also enables start.elf UART logging?
Outcome: answer
Answer: On a Raspberry Pi 5, the default UART used for bootloader UART debugging is UART10 [1], which is exposed on the debug UART connector [1]. The config.txt option that also enables start.elf UART logging is uart_2ndstage=1 [2].

Cited passages:

### [1] raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-uart:001 — https://www.raspberrypi.com/documentation/computers/raspberry-pi.html

```text
Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > BOOT_UART

If `1` then enable firmware debug output on the primary UART (the UART pointed to by `/dev/serial0`).

On Raspberry Pi 5, this is `UART10` by default, which is exposed on the debug UART connector. However, in some configurations, Raspberry Pi 5 exposes the primary UART on GPIO 14 and 15 (`UART0`). On Raspberry Pi 4, the primary UART is exposed on GPIO 14 and 15. For more information, see Primary and secondary UART.

Configure the receiving debug terminal at 115200 bps, 8 data bits, 1 stop bit, no parity.

Default: `0`
```

### [2] config-txt:boot-options-configuration-properties-uart-2ndstage:001 — https://www.raspberrypi.com/documentation/computers/config_txt.html

```text
config.txt > Boot Options > Configuration Properties > uart_2ndstage

If `uart_2ndstage` is `1` then enable debug logging to the UART. This option also automatically enables UART logging in `start.elf`. This is also described on the Boot options page.

The `BOOT_UART` property also enables bootloader UART logging but does not enable UART logging in `start.elf` unless `uart_2ndstage=1` is also set.

Default: `0`
```


## B-offline — Q-A-20

Question: how many terabytes can I write to the CM5's 64 GB eMMC before it wears out?
History: []
Retrieval query: how many terabytes can I write to the CM5's 64 GB eMMC before it wears out?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B-offline — Q-A-21

Question: how many hours does the default DHCP lease last on a Pi?
History: []
Retrieval query: how many hours does the default DHCP lease last on a Pi?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B-offline — Q-A-22

Question: how many times can I plug and unplug the CM5 carrier board connectors before they're rated to wear out?
History: []
Retrieval query: how many times can I plug and unplug the CM5 carrier board connectors before they're rated to wear out?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B-offline — Q-B-20

Question: what filter thread diameter does the recommended 16 mm HQ telephoto lens have?
History: []
Retrieval query: what filter thread diameter does the recommended 16 mm HQ telephoto lens have?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B-offline — Q-B-21

Question: what is the rated mating cycle count for the 22-pin CSI connector?
History: []
Retrieval query: what is the rated mating cycle count for the 22-pin CSI connector?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B-offline — Q-B-22

Question: what is the IMX355 sensor read noise in electrons RMS?
History: []
Retrieval query: what is the IMX355 sensor read noise in electrons RMS?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B-offline — Q-C-11

Question: What is the maximum permitted output voltage ripple of the official Pi 5 power supply?
History: []
Retrieval query: What is the maximum permitted output voltage ripple of the official Pi 5 power supply?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B-offline — Q-C-12

Question: How many erase cycles is the Pi 4 boot EEPROM rated for?
History: []
Retrieval query: How many erase cycles is the Pi 4 boot EEPROM rated for?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B-offline — Q-A-19

Question: what boot order value do I use on a Compute Module to try USB then eMMC?
History: []
Retrieval query: what boot order value do I use on a Compute Module to try USB then eMMC?
Outcome: answer
Answer: For USB boot failing over to eMMC, use `BOOT_ORDER=0xf15` [1].

Cited passages:

### [1] compute-module:compute-module-eeprom-bootloader-modify-the-bootloader-configuration:001 — https://www.raspberrypi.com/documentation/computers/compute-module.html

```text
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
```


## B-offline — Q-B-05

Question: what about on a 4?
History: [{"q": "which cable do I need to hook an official camera up to a Pi 5?", "a": "Use a Standard-Mini camera cable."}]
Retrieval query: which cable do I need to hook an official camera up to a Pi 5? what about on a 4?
Outcome: answer
Answer: On a Raspberry Pi 4, the camera connector is by the edge closest to you between the micro HDMI connector and the audio jack, and it is labelled CAMERA [2]. Raspberry Pi flagship models up to and including Raspberry Pi 4 use the standard, 15-pin connector and require the Standard-Standard camera cable provided with your camera [5].

Cited passages:

### [2] camera-software:install-a-raspberry-pi-camera-step-2-connect-the-cable-to-your-raspberry-pi:002 — https://www.raspberrypi.com/documentation/accessories/camera-software.html

```text
Camera Module software and installation > Install a Raspberry Pi camera > Step 2. Connect the cable to your Raspberry Pi

On Raspberry Pi 4, the camera connector is by the edge closest to you between the micro HDMI connector and the audio jack. It’s labelled CAMERA.

On Raspberry Pi 5, the two camera and display connectors are by the edge closest to you between the micro HDMI connector and the Ethernet port. They’re labelled CAM/DISP0 and CAM/DISP1. You can use either of these connectors for your camera.

On Raspberry Pi Compute Module 1/3/3+ IO board, the two camera connectors are on the left edge (the edge closest to the logo on the IO board) at the end closest to you. They’re labelled CAM0 and CAM1. You can use either of these connectors for your camera.

On Raspberry Pi Compute Module 4 IO board, the two camera connectors are by the far left corner. They’re labelled CAM0 and CAM1. You can use either of these connectors for your camera.
```

### [5] camera-software:install-a-raspberry-pi-camera-step-1-prepare:001 — https://www.raspberrypi.com/documentation/accessories/camera-software.html

```text
Camera Module software and installation > Install a Raspberry Pi camera > Step 1. Prepare

Warning | Cameras are sensitive to static. Earth yourself prior to handling the PCB. If you don’t have an earthing strap, you can touch a sink tap or similar to earth yourself.

To complete this procedure, you need the following items:

A Raspberry Pi board with a camera connector.

A Raspberry Pi camera.

Some cameras might come with a small piece of translucent blue plastic film covering the lens. This is only present to protect the lens during shipping. To remove it, gently peel it off.

The appropriate cable to connect the camera and board.

All Raspberry Pi cameras use the standard, 15-pin connector.

Raspberry Pi flagship models up to and including Raspberry Pi 4 use the standard, 15-pin connector. For these boards, use the Standard-Standard camera cable provided with your camera.

Raspberry Pi 5, all Raspberry Pi Zero models, and Compute Module IO boards use the mini, 22-pin connector. For these boards, use the Standard-Mini camera cable.

Some Compute Module Development Kits come with a Compute Module Camera and Display Adaptor (CMCDA) board, which converts the mini, 22-pin connector on the IO board into a standard, 15-pin connector.
```


## B-offline — Q-B-11

Question: and if I want no window at all?
History: [{"q": "what command keeps the rpicam-hello preview running forever?", "a": "Run rpicam-hello --timeout 0."}]
Retrieval query: and if I want no window at all?
Outcome: answer
Answer: To have no preview window at all, you can use the `nopreview` option or its alias `-n` [1].

Cited passages:

### [1] camera-software:rpicam-apps-options-reference-common-options-nopreview:001 — https://www.raspberrypi.com/documentation/accessories/camera-software.html

```text
Camera Module software and installation > rpicam-apps options reference > Common options > nopreview

Alias: `-n`

Causes the application to not display a preview window at all. Does not accept a value.
```


## B-offline — Q-B-14

Question: Which Pi models support the experimental IPv6 netboot feature?
History: [{"q": "how long can the Camera Module 2 expose a photo for at most?", "a": "11.76 seconds."}]
Retrieval query: Which Pi models support the experimental IPv6 netboot feature?
Outcome: answer
Answer: The experimental IPv6 netboot feature only works on Raspberry Pi 4 and Compute Module 4 [2].

Cited passages:

### [2] remote-access:network-boot-using-ipv6:001 — https://www.raspberrypi.com/documentation/computers/remote-access.html

```text
Remote access > Network boot using IPv6

There are 4 stages to booting a Raspberry Pi computer over the network:

The bootloader negotiates to get an IP address and the details of a TFTP server using DHCP.

The bootloader loads the firmware through TFTP and hands over the boot process to the firmware, passing it the details of the network.

The firmware loads the kernel and command line through TFTP.

The kernel boots the rest of the system, loading the root filesystem (rootfs) through NFS or some other mechanism.

The bootloader and firmware (stages 1 to 3) have been enhanced to support booting over IPv6.

Important | IPv6 netboot is an experimental alpha feature and depending on feedback, we might need to change how it works in future. This only works on Raspberry Pi 4 and Compute Module 4.
```


## B-offline — Q-B-18

Question: does changing the filename extension in rpicam-still change the image format?
History: []
Retrieval query: does changing the filename extension in rpicam-still change the image format?
Outcome: abstain
Answer: I cannot answer from the available evidence.

Cited passages:
- None


## B-offline — Q-C-03

Question: Which UART does the Pi 5 use by default for bootloader debug output?
History: []
Retrieval query: Which UART does the Pi 5 use by default for bootloader debug output?
Outcome: answer
Answer: By default, the Raspberry Pi 5 uses UART10 for bootloader debug output, which is exposed on the dedicated debug UART connector [1].

Cited passages:

### [1] raspberry-pi:raspberry-pi-bootloader-configuration-configuration-properties-boot-uart:001 — https://www.raspberrypi.com/documentation/computers/raspberry-pi.html

```text
Raspberry Pi computer hardware > Raspberry Pi bootloader configuration > Configuration properties > BOOT_UART

If `1` then enable firmware debug output on the primary UART (the UART pointed to by `/dev/serial0`).

On Raspberry Pi 5, this is `UART10` by default, which is exposed on the debug UART connector. However, in some configurations, Raspberry Pi 5 exposes the primary UART on GPIO 14 and 15 (`UART0`). On Raspberry Pi 4, the primary UART is exposed on GPIO 14 and 15. For more information, see Primary and secondary UART.

Configure the receiving debug terminal at 115200 bps, 8 data bits, 1 stop bit, no parity.

Default: `0`
```


## B-offline — Q-C-08

Question: Which config.txt setting stops firmware reading the HAT EEPROM at power-up, and what value?
History: []
Retrieval query: Which config.txt setting stops firmware reading the HAT EEPROM at power-up, and what value?
Outcome: answer
Answer: The setting is `force_eeprom_read` and it should be set to `0` [1].

Cited passages:

### [1] config-txt:boot-options-force-eeprom-read:001 — https://www.raspberrypi.com/documentation/computers/config_txt.html

```text
config.txt > Boot Options > force_eeprom_read

Set this option to `0` to prevent the firmware from trying to read an I2C HAT EEPROM (connected to pins ID_SD & ID_SC) at power up. See also `disable_poe_fan`.
```



## Owner confirmation

The owner approved the judgments above, including the recorded qualifications. The entries retain the AI-assisted assessment provenance.

| Entry | Owner confirmation / corrections |
| --- | --- |
| A — Q-A-20 | Approved |
| A — Q-A-21 | Approved |
| A — Q-A-22 | Approved |
| A — Q-B-20 | Approved |
| A — Q-B-21 | Approved |
| A — Q-B-22 | Approved |
| A — Q-C-11 | Approved |
| A — Q-C-12 | Approved |
| A — Q-B-10 | Approved |
| A — Q-C-03 | Approved |
| A — Q-C-08 | Approved |
| B — Q-A-20 | Approved |
| B — Q-A-21 | Approved |
| B — Q-A-22 | Approved |
| B — Q-B-20 | Approved |
| B — Q-B-21 | Approved |
| B — Q-B-22 | Approved |
| B — Q-C-11 | Approved |
| B — Q-C-12 | Approved |
| B — Q-A-04 | Approved |
| B — Q-B-14 | Approved |
| B — Q-B-16 | Approved |
| B — Q-C-02 | Approved |
| B — Q-C-09 | Approved |
| B-offline — Q-A-20 | Approved |
| B-offline — Q-A-21 | Approved |
| B-offline — Q-A-22 | Approved |
| B-offline — Q-B-20 | Approved |
| B-offline — Q-B-21 | Approved |
| B-offline — Q-B-22 | Approved |
| B-offline — Q-C-11 | Approved |
| B-offline — Q-C-12 | Approved |
| B-offline — Q-A-19 | Approved |
| B-offline — Q-B-05 | Approved |
| B-offline — Q-B-11 | Approved |
| B-offline — Q-B-14 | Approved |
| B-offline — Q-B-18 | Approved |
| B-offline — Q-C-03 | Approved |
| B-offline — Q-C-08 | Approved |

Approval: project owner, as reported in the release instruction.
