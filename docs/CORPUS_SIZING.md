# Corpus sizing dry run

Status: historical sizing estimates; D-001 is now DECIDED. The final frozen selection and current estimate are recorded below. Checked 2026-12-18. Direct downloads into ignored scratch failed with HTTP 403. The web reader returned numbered, rendered lines for each candidate; all reported lines were sampled and deduplicated by line number. Counts below use whitespace-separated words in rendered lines from the page title onward, multiplied by 1.33 and rounded. They include rendered markup, code, and possibly footer text, and are not tokenizer or parsed-corpus counts. Table counts are estimates from rendered Markdown separator lines, not HTML table counts; they can include non-table separators. Estimated chunk ranges divide estimated tokens by 350 and 200, rounded up, without heading or table-row effects. Actual heading-aware chunks may differ substantially.

| Page | Estimated tokens | Estimated chunks (200–350 tokens) | Estimated tables |
| --- | ---: | ---: | ---: |
| [Computer hardware](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) | 42,806 | 123–215 | 41 |
| [Configuration](https://www.raspberrypi.com/documentation/computers/configuration.html) | 48,235 | 138–242 | 16 |
| [config.txt](https://www.raspberrypi.com/documentation/computers/config_txt.html) | 15,290 | 44–77 | 10 |
| [Compute Module hardware](https://www.raspberrypi.com/documentation/computers/compute-module.html) | 13,944 | 40–70 | 7 |
| [Camera hardware](https://www.raspberrypi.com/documentation/accessories/camera.html) | 3,542 | 11–18 | 4 |
| [Camera software](https://www.raspberrypi.com/documentation/accessories/camera-software.html) | 32,193 | 92–161 | 19 |
| [Camera Module 2](https://www.raspberrypi.com/documentation/accessories/camera-module-2.html) | 737 | 3–4 | 0 |
| [High Quality Camera](https://www.raspberrypi.com/documentation/accessories/high-quality-camera.html) | 1,479 | 5–8 | 2 |
| [Remote access](https://www.raspberrypi.com/documentation/computers/remote-access.html) | 14,913 | 43–75 | 1 |
| [Getting started](https://www.raspberrypi.com/documentation/computers/getting-started.html) | 9,893 | 29–50 | 4 |

The full ten-page estimate is about 183,032 tokens, or approximately 523–916 chunks by division; heading boundaries, short sections, and table preservation change that estimate. A 275-token midpoint gives about 666 chunks. This is above the target at the midpoint and makes explicit boundaries useful.

## Heading outline (page title and second-level headings)

- **Computer hardware:** 40-pin GPIO header; GPIO pads control; Product compliance and safety; Frequency management and thermal control; Raspberry Pi boot EEPROM; Boot diagnostics; Raspberry Pi boot modes; USB boot modes; USB mass storage boot; Network booting; GPIO boot mode; NVMe SSD boot; HTTP boot; Boot sequence; EEPROM boot flow; Raspberry Pi bootloader configuration; Display Parallel Interface (DPI); Industrial use of the Raspberry Pi; OTP register and bit definitions; Raspberry Pi connector for PCIe; Power button; Power supply; Real Time Clock (RTC); Serial peripheral interface (SPI); Universal Serial Bus (USB); Raspberry Pi revision codes.
- **Configuration:** Configuration methods; Desktop appearance; Audio and visual output; Networking; Wireless connection; Keyboard, system, and localisation; User access and management; Remote access; Hardware communication; Performance; LED behaviour; Boot behaviour; Firmware; External storage; Further reference.
- **config.txt:** What is `config.txt`?; `autoboot.txt`; Common options; Onboard analogue audio (3.5 mm jack); HDMI audio; Boot Options; GPIO control; Overclocking options; Conditional filters; Memory options; Licence key and codec options; Video options; Camera settings.
- **Compute Module hardware:** Compute Modules; Companion boards; CM5 and CM5IO accessories; Flash an image to a Compute Module; Compute Module EEPROM bootloader; Wire peripherals; Attach a Camera Module; Attach a Touch Display LCD panel; Specifications.
- **Camera hardware:** Camera Hardware; Hardware specifications; IR filter; Mechanical drawings and schematics; Pinout information.
- **Camera software:** Install a Raspberry Pi camera; `rpicam-apps`; Stream video over a network with `rpicam-apps`; `rpicam-apps` options reference; Post-processing with `rpicam-apps`; Advanced `rpicam-apps`; Use a USB webcam; V4L2 drivers; Unicam; Troubleshooting; Getting help.
- **Camera Module 2:** Camera Module 2; Variants; Sensor change.
- **High Quality Camera:** Transmission characteristics; Recommended lenses; Synchronous captures.
- **Remote access:** Introduction to remote access; Find the IP address of your Raspberry Pi; Access a remote terminal with SSH; Screen share with VNC; Remote access with Raspberry Pi Connect; Share files with SCP; Synchronise folders between computers with `rsync`; Network File System (NFS); Samba (SMB/CIFS); Set up an Apache web server; Network boot your Raspberry Pi; Network boot using IPv6.
- **Getting started:** Hardware prerequisites; Networking; Set up your Raspberry Pi; Install an OS onto boot media; Configuration; Shutdown options; Troubleshooting; Next steps.

## Duplicate evidence and entity checks

- Camera hardware repeats specifications for Camera Module 2 and High Quality Camera that also occur on the individual camera pages; the 8-megapixel Module 2 and IMX219/IMX355 sensor distinction appears in the comparison and Module 2 pages. Repeated facts can put multiple valid supporting chunks in different pages; relevance must be measured against evidence snippets rather than an assumed unique source.
- Computer hardware and Getting started both discuss Pi 4/Pi 5 power and hardware; Computer hardware and Compute Module hardware discuss EEPROM boot; Configuration and config.txt overlap in boot/configuration guidance. This increases duplicate-evidence risk and should be considered when humans choose snippets.
- Page-text checks support Pi 4/Pi 5 and Compute Module on computer hardware; Pi 5 versus earlier UARTs on Configuration; `config.txt`/`autoboot.txt` and Pi 4/Pi 5 on config.txt; CM4/CM5 and SBC on Compute Module; camera models and 15-/22-pin connectors on camera hardware; `rpicam` apps and CAM0/CAM1 on camera software; IMX219/IMX355 on Camera Module 2; M12/C/CS mounts on High Quality Camera; and headless/desktop and Pi 4/Pi 5 on Getting started.
- Camera Module 3 is not present in the Module 2 page text, and Camera Module 2 is not present in the High Quality Camera page text. Touch Display 2 and camera connectors were not found on the Touch Display page. Those unsupported within-page pairs were removed from the proposal; cross-page comparisons remain possible through camera hardware.

## Remote access and historical swap

[Remote access](https://www.raspberrypi.com/documentation/computers/remote-access.html) was verified reachable as built HTML. Its outline is Introduction to remote access; Find the IP address of your Raspberry Pi; Access a remote terminal with SSH; Screen share with VNC; Remote access with Raspberry Pi Connect; Share files with SCP; Synchronise folders between computers with `rsync`; Network File System (NFS); Samba (SMB/CIFS); Set up an Apache web server; Network boot your Raspberry Pi; Network boot using IPv6. Its full-page estimate is 14,913 tokens, 43–75 chunks, and one rendered table separator. Restricting it to the two network boot sections could strengthen boot/EEPROM coverage versus Touch Display, although it overlaps computer hardware and adds setup-heavy material. The swap was subsequently approved; the final boundaries are in D-001.

## Earlier proposed page list and section boundaries (historical; superseded by D-001)

1. Computer hardware: `40-pin GPIO header`; `Raspberry Pi boot EEPROM`; `Raspberry Pi bootloader configuration`; `Power supply`.
2. Configuration: `Networking`; `Wireless connection`; `Hardware communication`; `Boot behaviour`.
3. config.txt: `What is config.txt?`; `autoboot.txt`; `Common options`; `Boot Options`; `Conditional filters`; `Camera settings`.
4. Compute Module hardware: `Compute Modules`; `Compute Module EEPROM bootloader`; `Wire peripherals`; `Attach a Camera Module`.
5. Camera hardware: all sections.
6. Camera software: `Install a Raspberry Pi camera`; `rpicam-apps`; `rpicam-apps options reference`.
7. Camera Module 2: all sections.
8. High Quality Camera: all sections.
9. Getting started: all sections.
10. Remote access: `Network boot your Raspberry Pi`; `Network boot using IPv6`.

The first nine selections are approximately 74,150 estimated tokens (about 212–371 chunks by division, or 270 at 275 tokens). The two proposed Remote access sections add approximately 5,570 estimated tokens. The ten-page recommendation therefore totals approximately 79,720 tokens, or 228–399 chunks by division (about 290 at 275 tokens). The final Remote access section may include footer text, and the result is an estimate, not a verified chunk count. Recalculate against the approved snapshot and actual chunker before asserting corpus size. These were preliminary boundaries; D-001 records the final approved selection.

## Follow-up overlap and swap review (2026-12-18)

Remote access is in the frozen corpus; Touch Display was considered and excluded because the display/camera-connector comparison did not fit the evaluation. D-001 and the frozen manifest specify the two retained ranges and exclusions.

Within the proposed selected Hardware `Raspberry Pi bootloader configuration` section, `BOOT_ORDER=0xf21` means try SD, then network, then repeat; Remote access's Pi 4 client instructions use that same value and refer to this configuration. This is a concrete near-duplicate, although the tutorial adds the `raspi-config` steps. Both discuss network boot and EEPROM configuration more broadly. The Hardware page's separate `Network booting` section explains DHCP/TFTP and Pi 4/5 EEPROM boot and was subsequently added to the frozen boundaries. Human gold can list evidence snippets from both included places when each independently supports the question. No claim is made that this is the only overlap without testing actual chunks.

The Remote access IPv4 section includes a Pi 3 versus Pi 4 client setup and generic `Configure a network boot server` / `Set up NFS root` steps. Its IPv6 section explicitly describes the feature as experimental and limited to Pi 4 and Compute Module 4; its `Test setup` and server configuration are mostly generic. Neither of these two sections explicitly names Raspberry Pi 5, so they do not themselves provide a direct Pi 4-versus-Pi 5 comparison. The retained Hardware bootloader configuration does contain both Pi 4 and Pi 5 model identifiers; its `Power supply` section also compares those models. Do not infer a Pi 5-specific network-boot fact from the Remote access page's silence. Trimming generic setup would require a separate explicit decision and revised heading ranges.

The selected ten-page estimate after the swap remains approximately 79,720 tokens, or 228–399 chunks at 350–200 tokens (about 290 at 275). This range crosses the lower edge of the 250–600 target; only the midpoint is inside it. Section headings, tables, and actual tokenization can change the result.

## Approved generic setup exclusions (2026-12-18)

The human excluded `Configure a network boot server` and its descendant `Set up NFS root`, plus IPv6 `Test setup` and its descendants. The retained inclusive heading ranges are `Network boot your Raspberry Pi` through `Ethernet MAC address`, and `Network boot using IPv6` through `Kernel Boot`. See D-001 and the partial planning manifest for the boundaries and gold guidance.

The two retained Remote access excerpts contain approximately 565 and 610 rendered words respectively, about 1,560 estimated tokens combined. Adding these to the earlier nine-page estimate of about 74,150 tokens gives **about 75,710 estimated tokens**, or **217–379 chunks** by dividing by 350–200 (about **275** at 275 tokens). The midpoint remains above 250, but the range extends below it. These are estimates; actual table-preserving heading-aware chunking has not run.

## Frozen selection estimate (2026-12-18)

The human approved the page selections, added Hardware `Network booting`, and kept thermal/frequency control excluded. Recounting selected saved HTML gives approximately 73,690 tokens (whitespace words × 1.33): **211–369 chunks** at 350–200 tokens, about **268** at 275 tokens. Hardware contributes approximately 16,064 tokens, **46–81 chunks**, about **58.4** at 275, or **21.8%** of estimated tokens. This is an estimate; real chunking has not run. D-001 pre-registers the under-250 fallback and frozen hashes.
