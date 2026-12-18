# Row A: raw retrieval misses

Misses include incomplete Recall@5 or no Hit@1; ordered by Recall@5, then MRR, then question ID. No interpretation.

## Follow-up misses

### Q-A-05

Query: and all of them together?

Top 3 retrieved chunks:
- config-txt:conditional-filters-the-all-filter:001 | config.txt > Conditional filters > The [all] filter
- config-txt:conditional-filters-combine-conditional-filters:001 | config.txt > Conditional filters > Combine conditional filters
- config-txt:conditional-filters-model-filters:002 | config.txt > Conditional filters > Model filters

Gold snippet locations:
- Snippet: all GPIO pins combined can supply a maximum total current of 50 mA.
  - raspberry-pi:40-pin-gpio-header-gpio-pin-inputs-outputs-and-communication-protocols-outputs:001 | Raspberry Pi computer hardware > 40-pin GPIO header > GPIO pin inputs, outputs, and communication protocols > Outputs

### Q-A-06

Query: can I feed 5 volts into one of those?

Top 3 retrieved chunks:
- getting-started:hardware-prerequisites-power-supply-recommended-power-supply:001 | Getting started > Hardware prerequisites > Power supply > Recommended power supply
- getting-started:hardware-prerequisites-power-supply-recommended-power-supply:002 | Getting started > Hardware prerequisites > Power supply > Recommended power supply
- raspberry-pi:power-supply-typical-power-requirements:004 | Raspberry Pi computer hardware > Power supply > Typical power requirements

Gold snippet locations:
- Snippet: Raspberry Pi GPIO pins operate at 3.3 V and aren’t 5 V tolerant.
  - raspberry-pi:40-pin-gpio-header-gpio-pin-inputs-outputs-and-communication-protocols-inputs:001 | Raspberry Pi computer hardware > 40-pin GPIO header > GPIO pin inputs, outputs, and communication protocols > Inputs

### Q-A-08

Query: and for the full desktop version?

Top 3 retrieved chunks:
- camera-software:rpicam-apps-install-libcamera-and-rpicam-apps:001 | Camera Module software and installation > rpicam-apps > Install libcamera and rpicam-apps
- camera-software:rpicam-apps-options-reference-common-options-qt-preview:001 | Camera Module software and installation > rpicam-apps options reference > Common options > qt-preview
- configuration:boot-behaviour-configure-splash-screens-customise-the-early-boot-splash-screen:001 | Configuration > Boot behaviour > Configure splash screens > Customise the early boot splash screen

Gold snippet locations:
- Snippet: For Raspberry Pi OS Full (desktop with basic software and recommended applications), we recommend using an SD card with at least 32 GB of storage.
  - getting-started:hardware-prerequisites-boot-media-recommended-minimum-storage-requirements:001 | Getting started > Hardware prerequisites > Boot media > Recommended minimum storage requirements

### Q-A-11

Query: what if I give one a negative number?

Top 3 retrieved chunks:
- camera-software:rpicam-apps-options-reference-libav-options-audio-samplerate:001 | Camera Module software and installation > rpicam-apps options reference > libav options > audio-samplerate
- raspberry-pi:power-supply-power-supply-warnings:001 | Raspberry Pi computer hardware > Power supply > Power supply warnings
- config-txt:conditional-filters-the-serial-number-filter:001 | config.txt > Conditional filters > The serial number filter

Gold snippet locations:
- Snippet: your Raspberry Pi only connects to a network with negative priority if no other known network is available.
  - configuration:networking-set-network-priority:001 | Configuration > Networking > Set network priority

### Q-B-03

Query: how can I check which one I have from terminal?

Top 3 retrieved chunks:
- config-txt:conditional-filters-the-edid-filter:002 | config.txt > Conditional filters > The [EDID=*] filter
- config-txt:conditional-filters-the-expression-filter-boot-arg1:002 | config.txt > Conditional filters > The expression filter > boot_arg1
- config-txt:autoboot-txt-example-update-flow-for-a-b-booting-committing-or-cancelling-the-update:002 | config.txt > autoboot.txt > Example update flow for A/B booting > Committing or cancelling the update

Gold snippet locations:
- Snippet: Run the following command:  rpicam-hello --list-cameras  The terminal returns a list of connected cameras, including the sensor type.
  - camera-module-2:sensor-change-identifying-the-sensor:001 | Camera Module 2 > Sensor change > Identifying the sensor

## Standalone misses

### Q-C-05

Query: Which config.txt model filter covers the Pi 4B and Pi 400?

Top 3 retrieved chunks:
- config-txt:conditional-filters-the-serial-number-filter:002 | config.txt > Conditional filters > The serial number filter
- config-txt:conditional-filters-model-filters:003 | config.txt > Conditional filters > Model filters
- config-txt:conditional-filters-the-none-filter:001 | config.txt > Conditional filters > The [none] filter

Gold snippet locations:
- Snippet: `[pi4]` | 4B, 400, Compute Module 4, Compute Module 4S
  - config-txt:conditional-filters-model-filters:001 | config.txt > Conditional filters > Model filters

### Q-B-04

Query: which cable do I need to hook an official camera up to a Pi 5?

Top 3 retrieved chunks:
- camera-software:install-a-raspberry-pi-camera-step-2-connect-the-cable-to-your-raspberry-pi:003 | Camera Module software and installation > Install a Raspberry Pi camera > Step 2. Connect the cable to your Raspberry Pi
- camera-software:install-a-raspberry-pi-camera-step-3-connect-the-cable-to-the-camera:001 | Camera Module software and installation > Install a Raspberry Pi camera > Step 3. Connect the cable to the camera
- camera-software:install-a-raspberry-pi-camera-step-2-connect-the-cable-to-your-raspberry-pi:001 | Camera Module software and installation > Install a Raspberry Pi camera > Step 2. Connect the cable to your Raspberry Pi

Gold snippet locations:
- Snippet: Raspberry Pi 5, all Raspberry Pi Zero models, and Compute Module IO boards use the mini, 22-pin connector. For these boards, use the Standard-Mini camera cable.
  - camera-software:install-a-raspberry-pi-camera-step-1-prepare:001 | Camera Module software and installation > Install a Raspberry Pi camera > Step 1. Prepare

