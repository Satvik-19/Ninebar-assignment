# D-001 | Raspberry Pi documentation corpus

- Context: Freeze the question corpus before human gold writing or any retrieval, retaining evidence useful for Pi 4/Pi 5 follow-ups, specification tables, and exact options.
- Options: Full pages or human-approved, section-bounded built HTML pages; Touch Display or targeted Remote access network boot sections.
- Decision: The human approved the ten saved pages and boundaries below, including Network booting and excluding Touch Display. Freeze raw SHA-256 hashes and manifest boundaries; no ingestion has occurred.
- Tradeoff accepted: The 200–350-token size estimate is approximate; overlapping evidence may be returned from multiple sources.
- Revisit if: The post-ingestion chunk count is under 250, or another documented change is needed.
- Decided by: Human.
- Status: DECIDED (2026-12-18).
- Snapshot provenance: Human browser save as HTML-only; may be browser-serialized rather than byte-identical to a server response. Scripted direct requests returned HTTP 403. Hashes and dates are in `data/manifest.json`.
- Freeze and changes: Boundaries and raw hashes are locked before gold writing and retrieval. Any later change requires a dated note here stating what changed and why, and whether it invalidates any gold question. Do not tune the corpus to evaluation results.
- Pre-registered fallback: Only if the actual post-ingestion chunk count is under 250, add back excluded Hardware sections in order, one at a time, stopping once the count reaches 250: (1) `Raspberry Pi boot modes`; (2) `NVMe SSD boot`; (3) `USB boot modes`; (4) `Frequency management and thermal control`. Record each addition with a dated note and gold impact. The first names Pi 4, the second Pi 5, the third does not explicitly name either, and the fourth describes both 4- and 5-series; this order reflects the human's stated priority.
- Gold guidance: Remote access names Pi 3/Pi 4 but does not explicitly name Pi 5; use Hardware for Pi 4 versus Pi 5 evidence. Where both pages independently support a gold answer, the human can list both snippets, including for `BOOT_ORDER=0xf21`. Excluded NFS root and server setup may inform human-written near-miss unanswerable questions; no questions have been written.
- Sizing: `docs/CORPUS_SIZING.md` contains estimates, not actual chunks. Check eLinux-derived attribution before submission without assuming which pages contain it.

## 2026-12-18 | Ingestion count and estimate

The human accepted the measured 638 chunks versus the earlier estimate of 211–369; the estimator undercounted. Frozen page boundaries and raw hashes are unchanged. The actual median is 150.5 model tokens, and repeated headings and table headers plus shorter heading-isolated chunks contribute to the difference. No gold questions exist, so this note invalidates none. The chunker is not yet frozen; any proposed change requires human approval before gold is written.

## Frozen selections

Each kept range is inclusive, including descendant headings up to the next indicated boundary. Exact heading sequences, stopping points, source URLs, dates, and hashes are in the manifest. Excluded lists describe nonselected top-level headings, plus explicitly excluded Remote access descendants.

### Raspberry Pi computer hardware

- URL: https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
- Kept: `40-pin GPIO header` → `RP1 products` (before next level-2 heading, or end of article); `Raspberry Pi boot EEPROM` → `EEPROM write protect` (before next level-2 heading, or end of article); `Network booting` → `DHCP request/reply/ack sequence not correctly implemented` (before next level-2 heading, or end of article); `Raspberry Pi bootloader configuration` → `[config.txt] section` (before next level-2 heading, or end of article); `Power supply` → `Back-powering` (before next level-2 heading, or end of article).
- Excluded: `GPIO pads control`; `Product compliance and safety`; `Frequency management and thermal control`; `Boot diagnostics`; `Raspberry Pi boot modes`; `USB boot modes`; `USB mass storage boot`; `GPIO boot mode`; `NVMe SSD boot`; `HTTP boot`; `Boot sequence`; `EEPROM boot flow`; `Display Parallel Interface (DPI)`; `Industrial use of the Raspberry Pi`; `OTP register and bit definitions`; `Raspberry Pi connector for PCIe`; `Power button`; `Real Time Clock (RTC)`; `Serial peripheral interface (SPI)`; `Universal Serial Bus (USB)`; `Raspberry Pi revision codes`.

### Configuration

- URL: https://www.raspberrypi.com/documentation/computers/configuration.html
- Kept: `Networking` → `Configure your Raspberry Pi to use a proxy server` (before next level-2 heading, or end of article); `Wireless connection` → `Connect Bluetooth peripherals` (before next level-2 heading, or end of article); `Hardware communication` → `Enable additional UARTs on Raspberry Pi 4, 400, CM4, and CM4S` (before next level-2 heading, or end of article); `Boot behaviour` → `Additional kernel command line entries` (before next level-2 heading, or end of article).
- Excluded: `Configuration methods`; `Desktop appearance`; `Audio and visual output`; `Keyboard, system, and localisation`; `User access and management`; `Remote access`; `Performance`; `LED behaviour`; `Firmware`; `External storage`; `Further reference`.

### config.txt

- URL: https://www.raspberrypi.com/documentation/computers/config_txt.html
- Kept: `What is config.txt?` → `Conditional filtering` (before next level-2 heading, or end of article); `autoboot.txt` → `Committing or cancelling the update` (before next level-2 heading, or end of article); `Common options` → `power_force_3v3_pwm` (before next level-2 heading, or end of article); `Boot Options` → `program_jtag_lock` (before next level-2 heading, or end of article); `Conditional filters` → `Combine conditional filters` (before next level-2 heading, or end of article); `Camera settings` → `awb_auto_is_greyworld` (before next level-2 heading, or end of article).
- Excluded: `Onboard analogue audio (3.5 mm jack)`; `HDMI audio`; `GPIO control`; `Overclocking options`; `Memory options`; `Licence key and codec options`; `Video options`.

### Compute Module hardware

- URL: https://www.raspberrypi.com/documentation/computers/compute-module.html
- Kept: `Compute Modules` → `Compute Module 1` (before next level-2 heading, or end of article); `Compute Module EEPROM bootloader` → `Modify the bootloader configuration` (before next level-2 heading, or end of article); `Wire peripherals` → `Attach an ENC28J60 SPI Ethernet controller on Bank 0` (before next level-2 heading, or end of article); `Attach a Camera Module` → `GPIO pins for shutdown` (before next level-2 heading, or end of article).
- Excluded: `Companion boards`; `CM5 and CM5IO accessories`; `Flash an image to a Compute Module`; `Attach a Touch Display LCD panel`; `Specifications`.

### Camera Module hardware

- URL: https://www.raspberrypi.com/documentation/accessories/camera.html
- Kept: `Camera Module hardware` → `Camera connector pinout (22-pin)` (end of article).
- Excluded: none.

### Camera Module software and installation

- URL: https://www.raspberrypi.com/documentation/accessories/camera-software.html
- Kept: `Install a Raspberry Pi camera` → `Step 4. Prepare the software` (before next level-2 heading, or end of article); `rpicam-apps` → `Dev packages` (before next level-2 heading, or end of article); `rpicam-apps options reference` → `gap` (before next level-2 heading, or end of article).
- Excluded: `Stream video over a network with rpicam-apps`; `Post-processing with rpicam-apps`; `Advanced rpicam-apps`; `Use a USB webcam`; `V4L2 drivers`; `Unicam`; `Troubleshooting`; `Getting help`.

### Camera Module 2

- URL: https://www.raspberrypi.com/documentation/accessories/camera-module-2.html
- Kept: `Camera Module 2` → `Updating your Linux driver` (end of article).
- Excluded: none.

### High Quality Camera

- URL: https://www.raspberrypi.com/documentation/accessories/high-quality-camera.html
- Kept: `High Quality Camera` → `Driver configuration` (end of article).
- Excluded: none.

### Getting started

- URL: https://www.raspberrypi.com/documentation/computers/getting-started.html
- Kept: `Getting started` → `Resources` (end of article).
- Excluded: none.

### Remote access

- URL: https://www.raspberrypi.com/documentation/computers/remote-access.html
- Kept: `Network boot your Raspberry Pi` → `Ethernet MAC address` (before Configure a network boot server); `Network boot using IPv6` → `Kernel Boot` (before Test setup).
- Excluded: `Introduction to remote access`; `Find the IP address of your Raspberry Pi`; `Access a remote terminal with SSH`; `Screen share with VNC`; `Remote access with Raspberry Pi Connect`; `Share files with SCP`; `Synchronise folders between computers with rsync`; `Network File System (NFS)`; `Samba (SMB/CIFS)`; `Set up an Apache web server`; `Configure a network boot server`; `Set up NFS root`; `Test setup`.
