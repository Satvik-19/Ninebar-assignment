# Camera Module software and installation

## camera-software:install-a-raspberry-pi-camera:001

Camera Module software and installation > Install a Raspberry Pi camera

The process for installing a Raspberry Pi camera is broadly the same for all combinations of camera and board. There are some differences in the connectors; these differences are noted in the following steps.

## camera-software:install-a-raspberry-pi-camera-step-1-prepare:001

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

## camera-software:install-a-raspberry-pi-camera-step-2-connect-the-cable-to-your-raspberry-pi:001

Camera Module software and installation > Install a Raspberry Pi camera > Step 2. Connect the cable to your Raspberry Pi

Note | If you intend to use the Active Cooler with Raspberry Pi 5, consider connecting the cable to the camera connector on your Raspberry Pi device before installing the Active Cooler. With the Active Cooler in place, accessing the camera connectors can be awkward.

Shut down your Raspberry Pi and disconnect it from power.

Locate the camera connector on your Raspberry Pi board.

The following descriptions assume that you’re holding your Raspberry Pi board with the chip and connectors facing up and the Raspberry Pi logo and board name in the correct orientation. For Raspberry Pi Zero boards without the logo on the top side, orient the board with the GPIO header along the edge furthest away from you.

On Raspberry Pi Zero devices, the camera connector is on the short edge to the right, opposite the SD card slot.

On Raspberry Pi flagship models prior to Raspberry Pi 4, the camera connector is by the edge closest to you between the HDMI connector and the audio jack. It’s labelled CAMERA.

## camera-software:install-a-raspberry-pi-camera-step-2-connect-the-cable-to-your-raspberry-pi:002

Camera Module software and installation > Install a Raspberry Pi camera > Step 2. Connect the cable to your Raspberry Pi

On Raspberry Pi 4, the camera connector is by the edge closest to you between the micro HDMI connector and the audio jack. It’s labelled CAMERA.

On Raspberry Pi 5, the two camera and display connectors are by the edge closest to you between the micro HDMI connector and the Ethernet port. They’re labelled CAM/DISP0 and CAM/DISP1. You can use either of these connectors for your camera.

On Raspberry Pi Compute Module 1/3/3+ IO board, the two camera connectors are on the left edge (the edge closest to the logo on the IO board) at the end closest to you. They’re labelled CAM0 and CAM1. You can use either of these connectors for your camera.

On Raspberry Pi Compute Module 4 IO board, the two camera connectors are by the far left corner. They’re labelled CAM0 and CAM1. You can use either of these connectors for your camera.

## camera-software:install-a-raspberry-pi-camera-step-2-connect-the-cable-to-your-raspberry-pi:003

Camera Module software and installation > Install a Raspberry Pi camera > Step 2. Connect the cable to your Raspberry Pi

On Raspberry Pi Compute Module 5 IO board, the two camera connectors are at the left end of the furthest edge. They’re labelled CAM/DISP0 and CAM/DISP1. You can use either of these connectors for your camera.

Open the flap on the connector.

If there’s a strip of film holding the connector flap closed, remove it.

Gently pull the flap out from the connector until you feel it stop. There’s now some freedom of movement in the flap.

Tilt the flap slightly away from the connector opening.

Insert the end of your camera cable with the metallic contacts facing away from the flap.

Ensure the camera cable is inserted firmly into the connector and is seated straight to correctly align all contacts. Take care not to bend the flexible cable at a sharp angle.

Close the connector flap by tilting it back towards the cable and pushing it down into the connector until you feel it click into place.

The flap holds the cable in place and ensures good contact between the connector pins and the metallic contacts of the cable.

You can remove a cable from the connector by reversing these steps.

## camera-software:install-a-raspberry-pi-camera-step-3-connect-the-cable-to-the-camera:001

Camera Module software and installation > Install a Raspberry Pi camera > Step 3. Connect the cable to the camera

Our cameras come with the Standard-Standard cable already attached. If you have removed this cable or want to switch to using a different cable, complete the following steps.

The camera connector is on the opposite side of the board to the camera lens. Hold the camera with the lens facing down or away from you.

Open the flap on the connector.

Gently pull the flap out from the connector until you feel it stop. There’s now some freedom of movement in the flap.

Tilt the flap slightly away from the connector opening.

Insert the end of your camera cable with the metallic contacts facing away from the flap and towards the camera board.

Ensure the camera cable is inserted firmly into the connector and is seated straight to correctly align all contacts. Take care not to bend the flexible cable at a sharp angle.

Close the connector flap by tilting it back towards the cable and pushing it down into the connector until you feel it click into place.

The flap holds the cable in place and ensures good contact between the connector pins and the metallic contacts of the cable.

You can remove a cable from the connector by reversing these steps.

## camera-software:install-a-raspberry-pi-camera-step-4-prepare-the-software:001

Camera Module software and installation > Install a Raspberry Pi camera > Step 4. Prepare the software

Reconnect your Raspberry Pi device to power and turn it on.

Ensure that your kernel and applications are all up to date by following the instructions on keeping your operating system up to date.

Follow the setup instructions for `rpicam-apps`.

(Optional) If you want to use the picamera2 Python library, follow the setup instructions for picamera2 Python library.

## camera-software:rpicam-apps:001

Camera Module software and installation > rpicam-apps

Note | From Raspberry Pi OS Bookworm onwards, the camera capture applications are named `rpicam-*`.

Raspberry Pi supplies a small set of example `rpicam-apps`. These CLI applications, built on top of `libcamera`, capture images and video from a camera.

These applications include:

`rpicam-hello`: A "hello world"-equivalent for cameras, which starts a camera preview stream and displays it on the screen.

`rpicam-jpeg`: Runs a preview window, then captures high-resolution still images.

`rpicam-still`: Emulates many of the features of the original `raspistill` application.

`rpicam-vid`: Captures video.

`rpicam-raw`: Captures raw (unprocessed Bayer) frames directly from the sensor.

`rpicam-detect`: Not built by default, but users can build it if they have TensorFlow Lite installed on their Raspberry Pi. Captures JPEG images when certain objects are detected.

## camera-software:rpicam-apps:002

Camera Module software and installation > rpicam-apps

Raspberry Pi OS includes the five basic `rpicam-apps`, so you can record images and videos using a camera even on a fresh Raspberry Pi OS installation.

You can create your own `rpicam`-based applications with custom functionality to suit your own requirements. The `rpicam-apps` source code is freely available under a BSD-2-Clause licence.

## camera-software:rpicam-apps-libcamera:001

Camera Module software and installation > rpicam-apps > libcamera

`libcamera` is an open-source software library aimed at supporting camera systems directly from the Linux operating system on Arm processors. Proprietary code running on the Broadcom GPU is minimised. For more information about `libcamera` see the `libcamera` website.

`libcamera` provides a C++ API that configures the camera, then allows applications to request image frames. These image buffers reside in system memory and can be passed directly to still image encoders (such as JPEG) or to video encoders (such as H.264). `libcamera` doesn’t encode or display images itself: that that functionality, use `rpicam-apps`.

You can find the source code in the official libcamera repository. The Raspberry Pi OS distribution uses a fork to control updates.

## camera-software:rpicam-apps-libcamera:002

Camera Module software and installation > rpicam-apps > libcamera

Underneath the `libcamera` core, we provide a custom pipeline handler. `libcamera` uses this layer to drive the sensor and image signal processor (ISP) on the Raspberry Pi. `libcamera` contains a collection of image-processing algorithms (IPAs) including auto exposure/gain control (AEC/AGC), auto white balance (AWB), and auto lens-shading correction (ALSC).

The Raspberry Pi implementation of `libcamera` supports the following cameras:

Official cameras:

OV5647 (V1)

IMX219 (V2 devices manufactured earlier than November 2026)

IMX355 (V2 devices manufactured later than Oct 2026)

IMX708 (V3)

IMX477 (HQ)

IMX500 (AI)

IMX296 (GS)

Third-party sensors:

IMX290

IMX327

IMX378

IMX519

OV9281

VD55G1

VD55G4

VD56G3

VD65G4

VD66GY

To extend support to a new sensor, contribute to `libcamera`.

## camera-software:rpicam-apps-rpicam-hello:001

Camera Module software and installation > rpicam-apps > rpicam-hello

`rpicam-hello` briefly displays a preview window containing the video feed from a connected camera. To use `rpicam-hello` to display a preview window for five seconds, run the following command in a terminal:

$ rpicam-hello

You can pass an optional duration (in milliseconds) with the `timeout` option. A value of `0` runs the preview indefinitely:

$ rpicam-hello --timeout 0

Use `Ctrl+C` in the terminal or the close button on the preview window to stop `rpicam-hello`.

## camera-software:rpicam-apps-rpicam-hello-display-an-image-sensor-preview:001

Camera Module software and installation > rpicam-apps > rpicam-hello > Display an image sensor preview

Most of the `rpicam-apps` display a preview image in a window. If there is no active desktop environment, the preview draws directly to the display using the Linux Direct Rendering Manager (DRM). Otherwise, `rpicam-apps` attempt to use the desktop environment. Both paths use zero-copy GPU buffer sharing: as a result, X forwarding is not supported.

If you run the X window server and want to use X forwarding, pass the `qt-preview` flag to render the preview window in a Qt window. The Qt preview window uses more resources than the alternatives.

Note | Older systems using Gtk2 might, when linked with OpenCV, produce `Glib-GObject` errors and fail to show the Qt preview window. In this case edit the file `/etc/xdg/qt5ct/qt5ct.conf` as root and replace the line containing `style=gtk2` with `style=gtk3`.

To suppress the preview window entirely, pass the `nopreview` flag:

$ rpicam-hello -n

## camera-software:rpicam-apps-rpicam-hello-display-an-image-sensor-preview:002

Camera Module software and installation > rpicam-apps > rpicam-hello > Display an image sensor preview

The `info-text` option displays image information on the window title bar using `%` directives. For example, the following command displays the current red and blue gain values:

$ rpicam-hello --info-text "red gain %rg, blue gain %bg"

For a full list of directives, see the `info-text` reference.

## camera-software:rpicam-apps-rpicam-jpeg:001

Camera Module software and installation > rpicam-apps > rpicam-jpeg

`rpicam-jpeg` helps you capture images on Raspberry Pi devices.

To capture a full resolution JPEG image and save it to a file named `test.jpg`, run the following command:

$ rpicam-jpeg --output test.jpg

You should see a preview window for five seconds. Then, `rpicam-jpeg` captures a full resolution JPEG image and saves it.

Use the `timeout` option to alter display time of the preview window. The `width` and `height` options change the resolution of the saved image. For example, the following command displays the preview window for 2 seconds, then captures and saves an image with a resolution of 640×480 pixels:

$ rpicam-jpeg --output test.jpg --timeout 2000 --width 640 --height 480

## camera-software:rpicam-apps-rpicam-still:001

Camera Module software and installation > rpicam-apps > rpicam-still

`rpicam-still`, like `rpicam-jpeg`, helps you capture images on Raspberry Pi devices. Unlike `rpicam-jpeg`, `rpicam-still` supports many options provided in the legacy `raspistill` application.

To capture a full resolution JPEG image and save it to a file named `test.jpg`, run the following command:

$ rpicam-still --output test.jpg

## camera-software:rpicam-apps-rpicam-still-encoders:001

Camera Module software and installation > rpicam-apps > rpicam-still > Encoders

`rpicam-still` can save images in multiple formats, including `png`, `bmp`, and both RGB and YUV binary pixel dumps. To read these binary dumps, any application reading the files must understand the pixel arrangement.

Use the `encoding` option to specify an output format. The file name passed to `output` has no impact on the output file type.

To capture a full resolution PNG image and save it to a file named `test.png`, run the following command:

$ rpicam-still --encoding png --output test.png

For more information about specifying an image format, see the `encoding` option reference.

## camera-software:rpicam-apps-rpicam-still-capture-raw-images:001

Camera Module software and installation > rpicam-apps > rpicam-still > Capture raw images

Raw images are the images produced directly by the image sensor, before any processing is applied to them either by the Image Signal Processor (ISP) or CPU. Colour image sensors usually use the Bayer format. Use the `raw` option to capture raw images.

To capture an image, save it to a file named `test.jpg`, and also save a raw version of the image to a file named `test.dng`, run the following command:

$ rpicam-still --raw --output test.jpg

`rpicam-still` saves raw images in the DNG (Adobe Digital Negative) format. To determine the filename of the raw images, `rpicam-still` uses the same name as the output file, with the extension changed to `.dng`. To work with DNG images, use an application like Dcraw or RawTherapee.

## camera-software:rpicam-apps-rpicam-still-capture-raw-images:002

Camera Module software and installation > rpicam-apps > rpicam-still > Capture raw images

DNG files contain metadata about the image capture, including black levels, white balance information and the colour matrix used by the ISP to produce the JPEG. Use ExifTool to view DNG metadata. The following output shows typical metadata stored in a raw image captured by a Raspberry Pi using the HQ camera:

## camera-software:rpicam-apps-rpicam-still-capture-raw-images:003

Camera Module software and installation > rpicam-apps > rpicam-still > Capture raw images

File Name                       : test.dng
Directory                       : .
File Size                       : 24 MB
File Modification Date/Time     : 2021:08:17 16:36:18+01:00
File Access Date/Time           : 2021:08:17 16:36:18+01:00
File Inode Change Date/Time     : 2021:08:17 16:36:18+01:00
File Permissions                : rw-r--r--
File Type                       : DNG
File Type Extension             : dng
MIME Type                       : image/x-adobe-dng
Exif Byte Order                 : Little-endian (Intel, II)
Make                            : Raspberry Pi
Camera Model Name               : /base/soc/i2c0mux/i2c@1/imx477@1a
Orientation                     : Horizontal (normal)
Software                        : rpicam-still
Subfile Type                    : Full-resolution Image
Image Width                     : 4056
Image Height                    : 3040
Bits Per Sample                 : 16
Compression                     : Uncompressed
Photometric Interpretation      : Color Filter Array
Samples Per Pixel               : 1
Planar Configuration            : Chunky
CFA Repeat Pattern Dim          : 2 2
CFA Pattern 2                   : 2 1 1 0
Black Level Repeat Dim          : 2 2
Black Level                     : 256 256 256 256
White Level                     : 4095
DNG Version                     : 1.1.0.0
DNG Backward Version            : 1.0.0.0
Unique Camera Model             : /base/soc/i2c0mux/i2c@1/imx477@1a
Color Matrix 1                  : 0.8545269369 -0.2382823821 -0.09044229197 -0.1890484985 1.063961506 0.1062747385 -0.01334283455 0.1440163847 0.2593136724
As Shot Neutral                 : 0.4754476844 1 0.413686484
Calibration Illuminant 1        : D65
Strip Offsets                   : 0
Strip Byte Counts               : 0
Exposure Time                   : 1/20
ISO                             : 400
CFA Pattern                     : [Blue,Green][Green,Red]
Image Size                      : 4056x3040
Megapixels                      : 12.3
Shutter Speed                   : 1/20

## camera-software:rpicam-apps-rpicam-still-capture-raw-images:004

Camera Module software and installation > rpicam-apps > rpicam-still > Capture raw images

To find the analogue gain, divide the ISO number by 100. The Auto White Balance (AWB) algorithm determines a single calibrated illuminant, which is always labelled `D65`.

## camera-software:rpicam-apps-rpicam-still-capture-long-exposures:001

Camera Module software and installation > rpicam-apps > rpicam-still > Capture long exposures

To capture very long exposure images, disable the Automatic Exposure/Gain Control (AEC/AGC) and Auto White Balance (AWB). These algorithms will otherwise force the user to wait for a number of frames while they converge.

To disable these algorithms, supply explicit values for gain and AWB. Because long exposures take plenty of time already, it often makes sense to skip the preview phase entirely with the `immediate` option.

To perform a 100 second exposure capture, run the following command:

$ rpicam-still -o long_exposure.jpg --shutter 100000000 --gain 1 --awbgains 1,1 --immediate

To find the maximum exposure times of official Raspberry Pi cameras, see the camera hardware specification.

## camera-software:rpicam-apps-rpicam-still-create-a-time-lapse-video:001

Camera Module software and installation > rpicam-apps > rpicam-still > Create a time lapse video

To create a time lapse video, capture a still image at a regular interval, such as once a minute, then use an application to stitch the pictures together into a video.

`rpicam-still` time lapse mode

`cron`

To use the built-in time lapse mode of `rpicam-still`, use the `timelapse` option. This option accepts a value representing the period of time you want your Raspberry Pi to wait between captures, in milliseconds.

First, create a directory where you can store your time lapse photos:

$ mkdir timelapse

Run the following command to create a time lapse over 30 seconds, recording a photo every two seconds, saving output into `image0000.jpg` through `image0013.jpg`:

$ rpicam-still --timeout 30000 --timelapse 2000 -o timelapse/image%04d.jpg

## camera-software:rpicam-apps-rpicam-still-create-a-time-lapse-video:002

Camera Module software and installation > rpicam-apps > rpicam-still > Create a time lapse video

You can also automate time lapses with `cron`. First, create the script, named `timelapse.sh` containing the following commands. Replace the `<username>` placeholder with the name of your user account on your Raspberry Pi:

#!/bin/bash
DATE=$(date +"%Y-%m-%d_%H%M")
rpicam-still -o /home/<username>/timelapse/$DATE.jpg

Then, make the script executable:

$ chmod +x timelapse.sh

Create the `timelapse` directory into which you’ll save time lapse pictures:

$ mkdir timelapse

Open your crontab for editing:

$ crontab -e

When you have the file open in an editor, add the following line to schedule an image capture every minute, replacing the `<username>` placeholder with the username of your primary user account:

* * * * * /home/<username>/timelapse.sh 2>&1

Save and exit, and you should see this message:

## camera-software:rpicam-apps-rpicam-still-create-a-time-lapse-video:003

Camera Module software and installation > rpicam-apps > rpicam-still > Create a time lapse video

crontab: installing new crontab

To stop recording images for the time lapse, run `crontab -e` again and remove the above line from your crontab.

## camera-software:rpicam-apps-rpicam-still-create-a-time-lapse-video-stitch-images-together:001

Camera Module software and installation > rpicam-apps > rpicam-still > Create a time lapse video > Stitch images together

When you have a series of time lapse photos, you probably want to combine them into a video. Use `ffmpeg` to do this on a Raspberry Pi.

First, install `ffmpeg`:

$ sudo apt install ffmpeg

Run the following command from the directory that contains the `timelapse` directory to convert your JPEG files into an mp4 video:

$ ffmpeg -r 10 -f image2 -pattern_type glob -i 'timelapse/*.jpg' -s 1280x720 -vcodec libx264 timelapse.mp4

The command above uses the following parameters:

`-r 10`: sets the frame rate (Hz value) to ten frames per second in the output video

`-f image2`: sets `ffmpeg` to read from a list of image files specified by a pattern

`-pattern_type glob`: use wildcard patterns (globbing) to interpret filename input with `-i`

## camera-software:rpicam-apps-rpicam-still-create-a-time-lapse-video-stitch-images-together:002

Camera Module software and installation > rpicam-apps > rpicam-still > Create a time lapse video > Stitch images together

`-i 'timelapse/*.jpg'`: specifies input files to match JPG files in the `timelapse` directory

`-s 1280x720`: scales to 720p

`-vcodec libx264` use the software x264 encoder.

`timelapse.mp4` The name of the output video file.

For more information about `ffmpeg` options, run `ffmpeg --help` in a terminal.

## camera-software:rpicam-apps-rpicam-vid:001

Camera Module software and installation > rpicam-apps > rpicam-vid

`rpicam-vid` helps you capture video on Raspberry Pi devices. `rpicam-vid` displays a preview window and writes an encoded bitstream to the specified output. This produces an unpackaged video bitstream that is not wrapped in any kind of container (such as an mp4 file) format.

Note | When available, `rpicam-vid` uses hardware H.264 encoding.

For example, the following command writes a ten-second video to a file named `test.h264`:

$ rpicam-vid -t 10s -o test.h264

You can play the resulting file with ffplay and other video players:

$ ffplay test.h264

Warning | Older versions of VLC were able to play H.264 files correctly, but recent versions don’t – displaying only a few, or possibly garbled, frames. Either use a different media player, or save your files in a more widely supported container format – such as MP4 (see below).

On Raspberry Pi 5, you can output to the MP4 container format directly by specifying the `mp4` file extension for your output file:

## camera-software:rpicam-apps-rpicam-vid:002

Camera Module software and installation > rpicam-apps > rpicam-vid

$ rpicam-vid  -t 10s -o test.mp4

On Raspberry Pi 4, or earlier devices, you can save MP4 files using:

$ rpicam-vid -t 10s --codec libav -o test.mp4

## camera-software:rpicam-apps-rpicam-vid-encoders:001

Camera Module software and installation > rpicam-apps > rpicam-vid > Encoders

`rpicam-vid` supports motion JPEG as well as both uncompressed and unformatted YUV420:

$ rpicam-vid -t 10000 --codec mjpeg -o test.mjpeg

$ rpicam-vid -t 10000 --codec yuv420 -o test.data

The `codec` option determines the output format, not the extension of the output file.

The `segment` option breaks output files up into chunks of the segment size (given in milliseconds). This is handy for breaking a motion JPEG stream up into individual JPEG files by specifying very short (1 millisecond) segments. For example, the following command combines segments of 1 millisecond with a counter in the output file name to generate a new filename for each segment:

$ rpicam-vid -t 10000 --codec mjpeg --segment 1 -o test%05d.jpeg

## camera-software:rpicam-apps-rpicam-vid-capture-high-framerate-video:001

Camera Module software and installation > rpicam-apps > rpicam-vid > Capture high framerate video

To minimise frame drops for high framerate (> 60fps) video, try the following configuration tweaks:

Set the H.264 target level to 4.2 with `--level 4.2`.

Disable software colour denoise processing by setting the `denoise` option to `cdn_off`.

Disable the display window with `nopreview` to free up some additional CPU cycles.

Set `force_turbo=1` in `/boot/firmware/config.txt` to ensure that the CPU clock does not throttle during video capture. For more information, see the `force_turbo` documentation.

Adjust the ISP output resolution with `--width 1280 --height 720` or something even lower to achieve your framerate target.

On Raspberry Pi 4, you can overclock the GPU to improve performance by adding `gpu_freq=550` or higher in `/boot/firmware/config.txt`. See the overclocking documentation for further details.

The following command demonstrates how you might achieve 1280×720 120fps video:

## camera-software:rpicam-apps-rpicam-vid-capture-high-framerate-video:002

Camera Module software and installation > rpicam-apps > rpicam-vid > Capture high framerate video

$ rpicam-vid --level 4.2 --framerate 120 --width 1280 --height 720 --save-pts timestamp.pts -o video.264 -t 10000 --denoise cdn_off -n

## camera-software:rpicam-apps-rpicam-vid-libav-integration-with-rpicam-vid:001

Camera Module software and installation > rpicam-apps > rpicam-vid > libav integration with rpicam-vid

`rpicam-vid` can use the `ffmpeg`/`libav` codec backend to encode audio and video streams. You can either save these streams to a file or stream them over the network. `libav` uses hardware H.264 video encoding when present.

To enable the `libav` backend, pass `libav` to the `codec` option:

$ rpicam-vid --codec libav --libav-format avi --libav-audio --output example.avi

## camera-software:rpicam-apps-rpicam-vid-low-latency-video-with-raspberry-pi-5:001

Camera Module software and installation > rpicam-apps > rpicam-vid > Low latency video with Raspberry Pi 5

Raspberry Pi 5 uses software video encoders. These generally output frames with a longer latency than the old hardware encoders, and this can sometimes be an issue for real-time streaming applications.

In this case, add the option `--low-latency` to the `rpicam-vid` command. This will alter certain encoder options to output the encoded frame more quickly.

The downside is that coding efficiency is (slightly) less good, and that the processor’s multiple cores might be used (slightly) less efficiently. The maximum framerate that can be encoded might be slightly reduced (though it will still easily achieve 1080p30).

## camera-software:rpicam-apps-rpicam-raw:001

Camera Module software and installation > rpicam-apps > rpicam-raw

`rpicam-raw` records video as raw Bayer frames directly from the sensor. It does not show a preview window. To record a two second raw clip to a file named `test.raw`, run the following command:

$ rpicam-raw -t 2000 -o test.raw

`rpicam-raw` outputs raw frames with no formatting information at all, one directly after another. The application prints the pixel format and image dimensions to the terminal window to help the user interpret the pixel data.

By default, `rpicam-raw` outputs raw frames in a single, potentially very large, file. Use the `segment` option to direct each raw frame to a separate file, using the `%05d` directive to make each frame filename unique:

$ rpicam-raw -t 2000 --segment 1 -o test%05d.raw

## camera-software:rpicam-apps-rpicam-raw:002

Camera Module software and installation > rpicam-apps > rpicam-raw

With a fast storage device, `rpicam-raw` can write 18 MB 12-megapixel HQ camera frames to disk at 10fps. `rpicam-raw` has no capability to format output frames as DNG files; for that functionality, use `rpicam-still`. Use the `framerate` option at a level beneath 10 to avoid dropping frames:

$ rpicam-raw -t 5000 --width 4056 --height 3040 -o test.raw --framerate 8

For more information on the raw formats, see the `mode` documentation.

## camera-software:rpicam-apps-rpicam-detect:001

Camera Module software and installation > rpicam-apps > rpicam-detect

Note | Raspberry Pi OS does not include `rpicam-detect`. However, you can build `rpicam-detect` if you have installed TensorFlow Lite. For more information, see the `rpicam-apps` build instructions. Don’t forget to pass `-Denable_tflite=enabled` when you run `meson`.

`rpicam-detect` displays a preview window and monitors the contents using a Google MobileNet v1 SSD (Single Shot Detector) neural network trained to identify about 80 classes of objects using the Coco dataset. `rpicam-detect` recognises people, cars, cats and many other objects.

Whenever `rpicam-detect` detects a target object, it captures a full-resolution JPEG. Then it returns to monitoring preview mode.

See the TensorFlow Lite object detector section for general information on model usage. For example, you might spy secretly on your cats while you are away with:

## camera-software:rpicam-apps-rpicam-detect:002

Camera Module software and installation > rpicam-apps > rpicam-detect

$ rpicam-detect -t 0 -o cat%04d.jpg --lores-width 400 --lores-height 300 --post-process-file object_detect_tf.json --object cat

## camera-software:rpicam-apps-configuration:001

Camera Module software and installation > rpicam-apps > Configuration

Most use cases work automatically with no need to alter the camera configuration. However, some common use cases do require configuration tweaks, including:

Third-party cameras (For any necessary configuration changes, see the manufacturer’s instructions.)

Using a non-standard driver or overlay with an official Raspberry Pi camera

Raspberry Pi OS recognises the following overlays in `/boot/firmware/config.txt`.

Camera Module | In `/boot/firmware/config.txt`
V1 camera (OV5647) | `dtoverlay=ov5647`

Camera Module | In `/boot/firmware/config.txt`
V2 camera (IMX219 or IMX355) | `dtoverlay=imx219`

Camera Module | In `/boot/firmware/config.txt`
HQ camera (IMX477) | `dtoverlay=imx477`

Camera Module | In `/boot/firmware/config.txt`
GS camera (IMX296) | `dtoverlay=imx296`

## camera-software:rpicam-apps-configuration:002

Camera Module software and installation > rpicam-apps > Configuration

Camera Module | In `/boot/firmware/config.txt`
Camera Module 3 (IMX708) | `dtoverlay=imx708`

Camera Module | In `/boot/firmware/config.txt`
IMX290 and IMX327 | `dtoverlay=imx290,clock-frequency=74250000` or `dtoverlay=imx290,clock-frequency=37125000` (both modules share the imx290 kernel driver; refer to instructions from the module vendor for the correct frequency)

Camera Module | In `/boot/firmware/config.txt`
IMX378 | `dtoverlay=imx378`

Camera Module | In `/boot/firmware/config.txt`
OV9281 | `dtoverlay=ov9281`

## camera-software:rpicam-apps-configuration:003

Camera Module software and installation > rpicam-apps > Configuration

To use one of these overlays, you must disable automatic camera detection. To disable automatic detection, set `camera_auto_detect=0` in `/boot/firmware/config.txt`. If `config.txt` already contains a line assigning an `camera_auto_detect` value, change the value to `0`. Reboot your Raspberry Pi with `sudo reboot` to load your changes.

If your Raspberry Pi has two camera connectors (Raspberry Pi 5 or one of the Compute Modules, for example), then you can specify the use of camera connector 0 by adding `,cam0` to the `dtoverlay` that you used from the table above. If you do not add this, it will default to checking camera connector 1. Note that for official Raspberry Pi camera modules connected to SBCs (not Compute Modules), auto-detection will correctly identify all the cameras connected to your device.

## camera-software:rpicam-apps-configuration-tweak-camera-behaviour-with-tuning-files:001

Camera Module software and installation > rpicam-apps > Configuration > Tweak camera behaviour with tuning files

The Raspberry Pi `libcamera` implementation includes a tuning file for each camera. This file controls algorithms and hardware to produce the best image quality. `libcamera` can only determine the sensor in use, not the module. As a result, some modules require a tuning file override. Use the `tuning-file` option to specify an override. You can also copy and alter existing tuning files to customise camera behaviour.

For example, the no-IR-filter (NoIR) versions of sensors use Auto White Balance (AWB) settings different from the standard versions. On a Raspberry Pi 5 or later, you can specify the the NoIR tuning file for the IMX219 sensor with the following command:

$ rpicam-hello --tuning-file /usr/share/libcamera/ipa/rpi/pisp/imx219_noir.json

Note | Raspberry Pi models prior to Raspberry Pi 5 use different tuning files. On those devices, use the files stored in `/usr/share/libcamera/ipa/rpi/vc4/` instead.

## camera-software:rpicam-apps-configuration-tweak-camera-behaviour-with-tuning-files:002

Camera Module software and installation > rpicam-apps > Configuration > Tweak camera behaviour with tuning files

`libcamera` maintains tuning files for a number of cameras, including third-party models. For instance, you can find the tuning file for the Soho Enterprises SE327M12 in `se327m12.json`.

## camera-software:rpicam-apps-use-multiple-cameras:001

Camera Module software and installation > rpicam-apps > Use multiple cameras

`rpicam-apps` has basic support for multiple cameras. You can attach multiple cameras to a Raspberry Pi in the following ways:

For Raspberry Pi Compute Modules, you can connect two cameras directly to a Raspberry Pi Compute Module I/O board. See the Compute Module documentation for further details. With this method, you can use both cameras simultaneously.

For Raspberry Pi 5, you can connect two cameras directly to the board using the dual MIPI connectors.

For other Raspberry Pi devices with a camera port, you can attach two or more cameras with a Video Mux board such as this third-party product. Since both cameras are attached to a single Unicam port, only one camera can be used at a time.

To list all the cameras available on your platform, use the `list-cameras` option. To choose which camera to use, pass the camera index to the `camera` option.

## camera-software:rpicam-apps-use-multiple-cameras:002

Camera Module software and installation > rpicam-apps > Use multiple cameras

Note | `libcamera` does not yet provide stereoscopic camera support. When running two cameras simultaneously, they must be run in separate processes, meaning there is no way to synchronise 3A operation between them. As a workaround, you could synchronise the cameras through an external sync signal for the HQ (IMX477) camera or use the software camera synchronisation support that is described below, switching the 3A to manual mode if necessary.

## camera-software:rpicam-apps-use-multiple-cameras-software-camera-synchronisation:001

Camera Module software and installation > rpicam-apps > Use multiple cameras > Software Camera Synchronisation

The Raspberry Pi libcamera implementation has the ability to synchronise the frames of different cameras using only software. This will cause one camera to adjust it’s frame timing so as to coincide as closely as possible with the frames of another camera. No soldering or hardware connections are required, and it will work with all Raspberry Pi camera modules, and even third party ones so long as their drivers implement frame duration control correctly.

How it works

The scheme works by designating one camera to be the server. The server will broadcast timing messages onto the network at regular intervals, such as once a second. Meanwhile other cameras, known as clients, can listen to these messages whereupon they can lengthen or shorten frame times slightly so as to pull them into sync with the server. This process is continual, though after the first adjustment, subsequent adjustments are normally small.

The client cameras can be attached to the same Raspberry Pi device as the server, or they can be attached to different Raspberry Pi devices on the same network. The camera model on the clients can match the server, or they can be different.

## camera-software:rpicam-apps-use-multiple-cameras-software-camera-synchronisation:002

Camera Module software and installation > rpicam-apps > Use multiple cameras > Software Camera Synchronisation

Clients and servers need to be set running at the same nominal framerate (such as 30fps). Note that there is no back-channel from the clients back to the server. It is solely the clients' responsibility to be up and running in time to match the server, and the server is completely unaware whether clients have synchronised successfully, or indeed whether there are any clients at all.

In normal operation, running the same make of camera on the same Raspberry Pi, we would expect the frame start times of the camera images to match within "several tens of microseconds". When the camera models are different this could be significantly larger as the cameras will probably not be able to match framerates exactly and will therefore be continually drifting apart (and brought back together with every timing message).

When cameras are on different devices, the system clocks should be synchronised using NTP (normally the case by default for Raspberry Pi OS), or if this is insufficiently precise, another protocol like PTP might be used. Any discrepancy between system clocks will feed directly into extra error in frame start times – even though the advertised timestamps on the frames will not tell you.

## camera-software:rpicam-apps-use-multiple-cameras-software-camera-synchronisation:003

Camera Module software and installation > rpicam-apps > Use multiple cameras > Software Camera Synchronisation

The Server

The server, as previously explained, broadcasts timing messages onto the network, by default every second. The server will run for a fixed number of frames, by default 100, after which it will inform the camera application on the device that the "synchronisation point" has been reached. At this moment, the application will start using the frames, so in the case of `rpicam-vid`, they will start being encoded and recorded. Recall that the behaviour and even existence of clients has no bearing on this.

If required, there can be several servers on the same network so long as they are broadcasting timing messages to different network addresses. Clients, of course, will have to be configured to listen for the correct address.

Clients

Clients listen out for server timing messages and, when they receive one, will shorten or lengthen a camera frame duration by the required amount so that subsequent frames will start, as far as possible, at the same moment as the server’s.

## camera-software:rpicam-apps-use-multiple-cameras-software-camera-synchronisation:004

Camera Module software and installation > rpicam-apps > Use multiple cameras > Software Camera Synchronisation

The clients learn the correct "synchronisation point" from the server’s messages, and just like the server, will signal the camera application at the same moment that it should start using the frames. So in the case of `rpicam-vid`, this is once again the moment at which frames will start being recorded.

Normally it makes sense to start clients before the server, as the clients will simply wait (the "synchronisation point" has not been reached) until a server is seen broadcasting onto the network. This obviously avoids timing problems where a server might reach its "synchronisation point" even before all the clients have been started!

Usage in `rpicam-vid`

We can use software camera synchronisation with `rpicam-vid` to record videos that are synchronised frame-by-frame. We’re going to assume we have two cameras attached, and we’re going to use camera 0 as the server, and camera 1 as the client. `rpicam-vid` defaults to a fixed 30 frames per second, which will be fine for us.

First we should start the client:

## camera-software:rpicam-apps-use-multiple-cameras-software-camera-synchronisation:005

Camera Module software and installation > rpicam-apps > Use multiple cameras > Software Camera Synchronisation

$ rpicam-vid -n -t 20s --camera 1 --codec libav -o client.mp4 --sync client

Note the `--sync client` parameter. This will record for 20 seconds but only after the synchronisation point has been reached. If necessary, it will wait indefinitely for the first server message.

To start the server:

$ rpicam-vid -n -t 20s --camera 0 --codec libav -o server.mp4 --sync server

This too will run for 20 seconds counting from when the synchronisation point is reached and the recording starts. With the default synchronisation settings (100 frames at 30fps) this means there will be just over 3 seconds for clients to get synchronised.

The server’s broadcast address and port, the frequency of the timing messages and the number of frames to wait for clients to synchronise, can all be changed in the camera tuning file. Clients only pay attention to the broadcast address here which should match the server’s; the other information will be ignored. For more information, see the Raspberry Pi Camera tuning guide.

## camera-software:rpicam-apps-use-multiple-cameras-software-camera-synchronisation:006

Camera Module software and installation > rpicam-apps > Use multiple cameras > Software Camera Synchronisation

In practical operation there are a few final points to be aware of:

The fixed framerate needs to be below the maximum framerate at which the camera can operate (in the camera mode that is being used). This is because the synchronisation algorithm might need to shorten camera frames so that clients can catch up with the server, and this will fail if it is already running as fast as it can.

Whilst camera frames should be correctly synchronised, at higher framerates or depending on system load, it is possible for frames, either on the clients or server, to be dropped. In these cases the frame timestamps will help an application to work out what has happened, though it’s usually simpler to try and avoid frame drops – perhaps by lowering the framerate, increasing the number of buffers being allocated to the camera queues (see the `--buffer-count` option), or reducing system load.

## camera-software:rpicam-apps-use-multiple-cameras-wired-synchronisation:001

Camera Module software and installation > rpicam-apps > Use multiple cameras > Wired synchronisation

The High Quality Camera and the Global Shutter Camera can also be synchronised with a wire between the cameras. After connecting and configuring the cameras as described on their pages, configure libcamera and start the cameras as follows.

## camera-software:rpicam-apps-use-multiple-cameras-wired-synchronisation-libcamera-configuration:001

Camera Module software and installation > rpicam-apps > Use multiple cameras > Wired synchronisation > Libcamera configuration

If the cameras don’t all start within 1 second, the `rpicam` applications can time out. To prevent this, edit a configuration file on any Raspberry Pi with sink cameras.

On Raspberry Pi 5 or Compute Module 5:

$ cp /usr/share/libcamera/pipeline/rpi/pisp/example.yaml timeout.yaml

On other Raspberry Pi models:

$ cp /usr/share/libcamera/pipeline/rpi/vc4/rpi_apps.yaml timeout.yaml

Now edit the copy. In both cases, delete the `#` (comment) from the `"camera_timeout_value_ms":` line, and change the number to `60000` (60 seconds).

## camera-software:rpicam-apps-use-multiple-cameras-wired-synchronisation-starting-the-cameras:001

Camera Module software and installation > rpicam-apps > Use multiple cameras > Wired synchronisation > Starting the cameras

Run the following commands to start the sink:

$ export LIBCAMERA_RPI_CONFIG_FILE=timeout.yaml
$ rpicam-vid --frames 300 --qt-preview -o sink.h264

Wait a few seconds, then run the following command to start the source:

$ rpicam-vid --frames 300 --qt-preview -o source.h264

Frames must be synchronised. Use `--frames` to ensure the same number of frames are captured, and that the recordings are exactly the same length. Running the sink first ensures that no frames are missed.

## camera-software:rpicam-apps-install-libcamera-and-rpicam-apps:001

Camera Module software and installation > rpicam-apps > Install libcamera and rpicam-apps

Raspberry Pi provides two `rpicam-apps` packages:

`rpicam-apps` contains full applications with support for previews using a desktop environment. This package is pre-installed in Raspberry Pi OS.

`rpicam-apps-lite` omits desktop environment support, and only makes the DRM preview available. This package is pre-installed in Raspberry Pi OS Lite.

## camera-software:rpicam-apps-install-libcamera-and-rpicam-apps-dependencies:001

Camera Module software and installation > rpicam-apps > Install libcamera and rpicam-apps > Dependencies

`rpicam-apps` depends on library packages named `library-name<n>`, where `<n>` is the ABI version. Your package manager should install these automatically.

## camera-software:rpicam-apps-install-libcamera-and-rpicam-apps-dev-packages:001

Camera Module software and installation > rpicam-apps > Install libcamera and rpicam-apps > Dev packages

You can rebuild `rpicam-apps` without building `libcamera` and `libepoxy` from scratch. For more information, see Building `rpicam-apps` without rebuilding `libcamera`.

## camera-software:rpicam-apps-options-reference-common-options:001

Camera Module software and installation > rpicam-apps options reference > Common options

The following options apply across all the `rpicam-apps` with similar or identical semantics, unless otherwise noted.

To pass one of the following options to an application, prefix the option name with `--`. If the option requires a value, pass the value immediately after the option name, separated by a single space. If the value contains a space, surround the value in quotes.

Some options have shorthand aliases, for example `-h` instead of `--help`. Use these shorthand aliases instead of the full option name to save space and time at the expense of readability.

## camera-software:rpicam-apps-options-reference-common-options-help:001

Camera Module software and installation > rpicam-apps options reference > Common options > help

Alias: `-h`

Prints the full set of options, along with a brief synopsis of each option. Does not accept a value.

## camera-software:rpicam-apps-options-reference-common-options-version:001

Camera Module software and installation > rpicam-apps options reference > Common options > version

Prints out version strings for `libcamera` and `rpicam-apps`. Does not accept a value.

Example output:

rpicam-apps build: ca559f46a97a 27-09-2021 (14:10:24)
libcamera build: v0.0.0+3058-c29143f7

## camera-software:rpicam-apps-options-reference-common-options-list-cameras:001

Camera Module software and installation > rpicam-apps options reference > Common options > list-cameras

Lists the detected cameras attached to your Raspberry Pi and their available sensor modes. Does not accept a value.

Sensor mode identifiers have the following form: `S<Bayer order><Bit-depth>_<Optional packing> : <Resolution list>`

Crop is specified in native sensor pixels (even in pixel binning mode) as `(<x>, <y>)/<Width>×<Height>`. `(x, y)` specifies the location of the crop window of size `width × height` in the sensor array.

For example, the following output displays information about an `IMX219` sensor at index 0 and an `IMX477` sensor at index 1:

## camera-software:rpicam-apps-options-reference-common-options-list-cameras:002

Camera Module software and installation > rpicam-apps options reference > Common options > list-cameras

Available cameras
-----------------
0 : imx219 [3280x2464] (/base/soc/i2c0mux/i2c@1/imx219@10)
    Modes: 'SRGGB10_CSI2P' : 640x480 [206.65 fps - (1000, 752)/1280x960 crop]
                             1640x1232 [41.85 fps - (0, 0)/3280x2464 crop]
                             1920x1080 [47.57 fps - (680, 692)/1920x1080 crop]
                             3280x2464 [21.19 fps - (0, 0)/3280x2464 crop]
           'SRGGB8' : 640x480 [206.65 fps - (1000, 752)/1280x960 crop]
                      1640x1232 [41.85 fps - (0, 0)/3280x2464 crop]
                      1920x1080 [47.57 fps - (680, 692)/1920x1080 crop]
                      3280x2464 [21.19 fps - (0, 0)/3280x2464 crop]
1 : imx477 [4056x3040] (/base/soc/i2c0mux/i2c@1/imx477@1a)
    Modes: 'SRGGB10_CSI2P' : 1332x990 [120.05 fps - (696, 528)/2664x1980 crop]
           'SRGGB12_CSI2P' : 2028x1080 [50.03 fps - (0, 440)/4056x2160 crop]
                             2028x1520 [40.01 fps - (0, 0)/4056x3040 crop]
                             4056x3040 [10.00 fps - (0, 0)/4056x3040 crop]

## camera-software:rpicam-apps-options-reference-common-options-list-cameras:003

Camera Module software and installation > rpicam-apps options reference > Common options > list-cameras

For the IMX219 sensor in the above example:

all modes have an `RGGB` Bayer ordering

all modes provide either 8-bit or 10-bit CSI2 packed readout at the listed resolutions

## camera-software:rpicam-apps-options-reference-common-options-camera:001

Camera Module software and installation > rpicam-apps options reference > Common options > camera

Selects the camera to use. Specify an index from the list of available cameras.

## camera-software:rpicam-apps-options-reference-common-options-config:001

Camera Module software and installation > rpicam-apps options reference > Common options > config

Alias: `-c`

Specify a file containing CLI options and values. Consider a file named `example_configuration.txt` that contains the following text, specifying options and values as key-value pairs, one option per line, long (non-alias) option names only:

timeout=99000
verbose=

Tip | Omit the leading `--` that you normally pass on the command line. For flags that lack a value, such as `verbose` in the above example, you must include a trailing `=`.

You could then run the following command to specify a timeout of 99000 milliseconds and verbose output:

$ rpicam-hello --config example_configuration.txt

## camera-software:rpicam-apps-options-reference-common-options-timeout:001

Camera Module software and installation > rpicam-apps options reference > Common options > timeout

Alias: `-t`

Default value: 5000 milliseconds (5 seconds)

Specify how long the application runs before closing. This value is interpreted as a number of milliseconds unless an optional suffix is used to change the unit. The suffix can be one of:

`min` – minutes

`s` or `sec` – seconds

`ms` – milliseconds (the default if no suffix used)

`us` – microseconds

`ns` – nanoseconds.

This time applies to both video recording and preview windows. When capturing a still image, the application shows a preview window for the length of time specified by the `timeout` parameter before capturing the output image.

To run the application indefinitely, specify a value of `0`. Floating point values are also permitted.

Example: `rpicam-hello -t 0.5min` would run for 30 seconds.

## camera-software:rpicam-apps-options-reference-common-options-preview:001

Camera Module software and installation > rpicam-apps options reference > Common options > preview

Alias: `-p`

Sets the location (x,y coordinates) and size (w,h dimensions) of the desktop or DRM preview window. Does not affect the resolution or aspect ratio of images requested from the camera. Scales image size and pillar or letterboxes image aspect ratio to fit within the preview window.

Pass the preview window dimensions in the following comma-separated form: `x,y,w,h`

Example: `rpicam-hello --preview 100,100,500,500`

## camera-software:rpicam-apps-options-reference-common-options-fullscreen:001

Camera Module software and installation > rpicam-apps options reference > Common options > fullscreen

Alias: `-f`

Forces the preview window to use the entire screen with no border or title bar. Scales image size and pillar or letterboxes image aspect ratio to fit within the entire screen. Does not accept a value.

## camera-software:rpicam-apps-options-reference-common-options-qt-preview:001

Camera Module software and installation > rpicam-apps options reference > Common options > qt-preview

Uses the Qt preview window, which consumes more resources than the alternatives, but supports X window forwarding. Incompatible with the `fullscreen` flag. Does not accept a value.

## camera-software:rpicam-apps-options-reference-common-options-preview-backend:001

Camera Module software and installation > rpicam-apps options reference > Common options > preview-backend

Forces a specific preview back end: `wayland-egl`, `egl`, `drm` or `qt`. If not specified, the application automatically selects a back end, preferring the native Wayland (`wayland-egl`) preview on Wayland desktop sessions.

Example: `rpicam-hello --preview-backend wayland-egl`

## camera-software:rpicam-apps-options-reference-common-options-nopreview:001

Camera Module software and installation > rpicam-apps options reference > Common options > nopreview

Alias: `-n`

Causes the application to not display a preview window at all. Does not accept a value.

## camera-software:rpicam-apps-options-reference-common-options-info-text:001

Camera Module software and installation > rpicam-apps options reference > Common options > info-text

Default value: `"#%frame (%fps fps) exp %exp ag %ag dg %dg"`

Sets the supplied string as the title of the preview window when running in a desktop environment. Supports the following image metadata substitutions:

Directive | Substitution
`%frame` | Sequence number of the frame.

Directive | Substitution
`%fps` | Instantaneous frame rate.

Directive | Substitution
`%exp` | Shutter speed used to capture the image, in microseconds.

Directive | Substitution
`%ag` | Analogue gain applied to the image in the sensor.

Directive | Substitution
`%dg` | Digital gain applied to the image by the ISP.

Directive | Substitution
`%rg` | Gain applied to the red component of each pixel.

Directive | Substitution
`%bg` | Gain applied to the blue component of each pixel.

Directive | Substitution
`%focus` | Focus metric for the image, where a larger value implies a sharper image.

Directive | Substitution
`%lp` | Current lens position in dioptres (1 / distance in metres).

## camera-software:rpicam-apps-options-reference-common-options-info-text:002

Camera Module software and installation > rpicam-apps options reference > Common options > info-text

Directive | Substitution
`%afstate` | Autofocus algorithm state (`idle`, `scanning`, `focused` or `failed`).

## camera-software:rpicam-apps-options-reference-common-options-width-and-height:001

Camera Module software and installation > rpicam-apps options reference > Common options > width and height

Each accepts a single number defining the dimensions, in pixels, of the captured image.

For `rpicam-still`, `rpicam-jpeg` and `rpicam-vid`, specifies output resolution.

For `rpicam-raw`, specifies raw frame resolution. For cameras with a 2×2 binned readout mode, specifying a resolution equal to or smaller than the binned mode captures 2×2 binned raw frames.

For `rpicam-hello`, has no effect.

Examples:

`rpicam-vid -o test.h264 --width 1920 --height 1080` captures 1080p video.

`rpicam-still -r -o test.jpg --width 2028 --height 1520` captures a 2028×1520 resolution JPEG. If used with the HQ camera, uses 2×2 binned mode, so the raw file (`test.dng`) contains a 2028×1520 raw Bayer image.

## camera-software:rpicam-apps-options-reference-common-options-viewfinder-width-and-viewfinder-height:001

Camera Module software and installation > rpicam-apps options reference > Common options > viewfinder-width and viewfinder-height

Each accepts a single number defining the dimensions, in pixels, of the image displayed in the preview window. Does not effect the preview window dimensions, since images are resized to fit. Does not affect captured still images or videos.

## camera-software:rpicam-apps-options-reference-common-options-mode:001

Camera Module software and installation > rpicam-apps options reference > Common options > mode

Allows you to specify a camera mode in the following colon-separated format: `<width>:<height>:<bit-depth>:<packing>`. The system selects the closest available option for the sensor if there is not an exact match for a provided value. You can use the packed (`P`) or unpacked (`U`) packing formats. Impacts the format of stored videos and stills, but not the format of frames passed to the preview window.

Bit-depth and packing are optional. Bit-depth defaults to 12. Packing defaults to `P` (packed).

For information about the bit-depth, resolution, and packing options available for your sensor, see `list-cameras`.

Examples:

`4056:3040:12:P` – 4056×3040 resolution, 12 bits per pixel, packed.

`1632:1224:10` – 1632×1224 resolution, 10 bits per pixel.

`2592:1944:10:U` – 2592×1944 resolution, 10 bits per pixel, unpacked.

`3264:2448` – 3264×2448 resolution.

## camera-software:rpicam-apps-options-reference-common-options-mode:002

Camera Module software and installation > rpicam-apps options reference > Common options > mode

Alternatively, specify a camera mode by its index in the mode list shown by `list-cameras`, counting from 0 in the order listed, as `<index>` or `<index>:<packing>`. Packing defaults to `P` (packed).

Examples:

`1` – the second mode in the list.

`0:U` – the first mode in the list, unpacked.

## camera-software:rpicam-apps-options-reference-common-options-mode-packed-format-details:001

Camera Module software and installation > rpicam-apps options reference > Common options > mode > Packed format details

The packed format uses less storage for pixel data.

On Raspberry Pi 4 and earlier devices, the packed format packs pixels using the MIPI CSI-2 standard. This means:

10-bit camera modes pack 4 pixels into 5 bytes. The first 4 bytes contain the 8 most significant bits (MSBs) of each pixel, and the final byte contains the 4 pairs of least significant bits (LSBs).

12-bit camera modes pack 2 pixels into 3 bytes. The first 2 bytes contain the 8 most significant bits (MSBs) of each pixel, and the final byte contains the 4 least significant bits (LSBs) of both pixels.

On Raspberry Pi 5 and later devices, the packed format compresses pixel values with a visually lossless compression scheme into 8 bits (1 byte) per pixel.

## camera-software:rpicam-apps-options-reference-common-options-mode-unpacked-format-details:001

Camera Module software and installation > rpicam-apps options reference > Common options > mode > Unpacked format details

The unpacked format provides pixel values that are much easier to manually manipulate, at the expense of using more storage for pixel data.

On all devices, the unpacked format uses 2 bytes per pixel.

On Raspberry Pi 4 and earlier devices, applications apply zero padding at the most significant end. In the unpacked format, a pixel from a 10-bit camera mode cannot exceed the value 1023.

On Raspberry Pi 5 and later devices, applications apply zero padding at the least significant end, so images use the full 16-bit dynamic range of the pixel depth delivered by the sensor.

## camera-software:rpicam-apps-options-reference-common-options-viewfinder-mode:001

Camera Module software and installation > rpicam-apps options reference > Common options > viewfinder-mode

Identical to the `mode` option, but it applies to the data passed to the preview window. For more information, see the `mode` documentation.

## camera-software:rpicam-apps-options-reference-common-options-lores-width-and-lores-height:001

Camera Module software and installation > rpicam-apps options reference > Common options > lores-width and lores-height

Delivers a second, lower-resolution image stream from the camera, scaled down to the specified dimensions.

Each accepts a single number defining the dimensions, in pixels, of the lower-resolution stream.

Available for preview and video modes. Not available for still captures. If you specify a aspect ratio different from the normal resolution stream, generates non-square pixels.

For `rpicam-vid`, disables extra colour-denoise processing.

Useful for image analysis when combined with image post-processing.

## camera-software:rpicam-apps-options-reference-common-options-hflip:001

Camera Module software and installation > rpicam-apps options reference > Common options > hflip

Flips the image horizontally. Does not accept a value.

## camera-software:rpicam-apps-options-reference-common-options-vflip:001

Camera Module software and installation > rpicam-apps options reference > Common options > vflip

Flips the image vertically. Does not accept a value.

## camera-software:rpicam-apps-options-reference-common-options-rotation:001

Camera Module software and installation > rpicam-apps options reference > Common options > rotation

Rotates the image extracted from the sensor. Accepts only the values 0 or 180.

## camera-software:rpicam-apps-options-reference-common-options-roi:001

Camera Module software and installation > rpicam-apps options reference > Common options > roi

Crops the image extracted from the full field of the sensor. Accepts four decimal values, ranged 0 to 1, in the following format: `<x>,<y>,<w>,h>`. Each of these values represents a percentage of the available width and heights as a decimal between 0 and 1.

These values define the following proportions:

`<x>`: X coordinates to skip before extracting an image

`<y>`: Y coordinates to skip before extracting an image

`<w>`: image width to extract

`<h>`: image height to extract

Defaults to `0,0,1,1` (starts at the first X coordinate and the first Y coordinate, uses 100% of the image width, uses 100% of the image height).

Examples:

`rpicam-hello --roi 0.25,0.25,0.5,0.5` selects exactly a half of the total number of pixels cropped from the centre of the image (skips the first 25% of X coordinates, skips the first 25% of Y coordinates, uses 50% of the total image width, uses 50% of the total image height).

## camera-software:rpicam-apps-options-reference-common-options-roi:002

Camera Module software and installation > rpicam-apps options reference > Common options > roi

`rpicam-hello --roi 0,0,0.25,0.25` selects exactly a quarter of the total number of pixels cropped from the top left of the image (skips the first 0% of X coordinates, skips the first 0% of Y coordinates, uses 25% of the image width, uses 25% of the image height).

## camera-software:rpicam-apps-options-reference-common-options-hdr:001

Camera Module software and installation > rpicam-apps options reference > Common options > hdr

Default value: `off`

Runs the camera in HDR mode. If passed without a value, assumes `auto`. Accepts one of the following values:

`off` – Disables HDR.

`auto` – Enables HDR on supported devices. Uses the sensor’s built-in HDR mode if available. If the sensor lacks a built-in HDR mode, uses on-board HDR mode, if available.

`single-exp` – Uses on-board HDR mode, if available, even if the sensor has a built-in HDR mode. If on-board HDR mode is not available, disables HDR.

Raspberry Pi 5 and later devices have an on-board HDR mode.

To check for built-in HDR modes in a sensor, pass this option in addition to `list-cameras`.

## camera-software:rpicam-apps-options-reference-camera-control-options:001

Camera Module software and installation > rpicam-apps options reference > Camera control options

The following options control image processing and algorithms that affect camera image quality.

## camera-software:rpicam-apps-options-reference-camera-control-options-sharpness:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > sharpness

Sets image sharpness. Accepts a numeric value along the following spectrum:

`0.0` applies no sharpening

values greater than `0.0`, but less than `1.0` apply less than the default amount of sharpening

`1.0` applies the default amount of sharpening

values greater than `1.0` apply extra sharpening

## camera-software:rpicam-apps-options-reference-camera-control-options-contrast:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > contrast

Specifies the image contrast. Accepts a numeric value along the following spectrum:

`0.0` applies minimum contrast

values greater than `0.0`, but less than `1.0` apply less than the default amount of contrast

`1.0` applies the default amount of contrast

values greater than `1.0` apply extra contrast

## camera-software:rpicam-apps-options-reference-camera-control-options-brightness:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > brightness

Specifies the image brightness, added as an offset to all pixels in the output image. Accepts a numeric value along the following spectrum:

`-1.0` applies minimum brightness (black)

`0.0` applies standard brightness

`1.0` applies maximum brightness (white)

For many use cases, prefer `ev`.

## camera-software:rpicam-apps-options-reference-camera-control-options-saturation:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > saturation

Specifies the image colour saturation. Accepts a numeric value along the following spectrum:

`0.0` applies minimum saturation (gray scale)

values greater than `0.0`, but less than `1.0` apply less than the default amount of saturation

`1.0` applies the default amount of saturation

values greater than `1.0` apply extra saturation

## camera-software:rpicam-apps-options-reference-camera-control-options-ev:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > ev

Specifies the exposure value (EV) compensation of the image in stops. Accepts a numeric value that controls target values passed to the Automatic Exposure/Gain Control (AEC/AGC) processing algorithm along the following spectrum:

`-10.0` applies minimum target values

`0.0` applies standard target values

`10.0` applies maximum target values

## camera-software:rpicam-apps-options-reference-camera-control-options-shutter:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > shutter

Specifies the exposure time, using the shutter, in microseconds. Gain can still vary when you use this option. If the camera runs at a framerate so fast it does not allow for the specified exposure time (for instance, a framerate of 1fps and an exposure time of 10000 microseconds), the sensor will use the maximum exposure time allowed by the framerate.

For a list of minimum and maximum shutter times for official cameras, see the camera hardware documentation. Values above the maximum result in undefined behaviour.

## camera-software:rpicam-apps-options-reference-camera-control-options-gain:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > gain

Alias: `--analoggain`

Sets the combined analogue and digital gain. When the sensor driver can provide the requested gain, only uses analogue gain. When analogue gain reaches the maximum value, the ISP applies digital gain. Accepts a numeric value.

For a list of analogue gain limits, for official cameras, see the camera hardware documentation.

Sometimes, digital gain can exceed 1.0 even when the analogue gain limit is not exceeded. This can occur in the following situations:

Either of the colour gains drops below 1.0, which will cause the digital gain to settle to 1.0/min(red_gain,blue_gain). This keeps the total digital gain applied to any colour channel above 1.0 to avoid discolouration artefacts.

Slight variances during Automatic Exposure/Gain Control (AEC/AGC) changes.

## camera-software:rpicam-apps-options-reference-camera-control-options-metering:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > metering

Default value: `centre`

Sets the metering mode of the Automatic Exposure/Gain Control (AEC/AGC) algorithm. Accepts the following values:

`centre` – centre weighted metering

`spot` – spot metering

`average` – average or whole frame metering

`custom` – custom metering mode defined in the camera tuning file

For more information on defining a custom metering mode, and adjusting region weights in existing metering modes, see the Tuning guide for the Raspberry Pi cameras and libcamera.

## camera-software:rpicam-apps-options-reference-camera-control-options-exposure:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > exposure

Sets the exposure profile. Changing the exposure profile should not affect the image exposure. Instead, different modes adjust gain settings to achieve the same net result. Accepts the following values:

`sport`: short exposure, larger gains

`normal`: normal exposure, normal gains

`long`: long exposure, smaller gains

You can edit exposure profiles using tuning files. For more information, see the Tuning guide for the Raspberry Pi cameras and libcamera.

## camera-software:rpicam-apps-options-reference-camera-control-options-awb:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > awb

Sets the Auto White Balance (AWB) mode. Accepts the following values:

Mode name | Colour temperature range
`auto` | 2500K to 8000K

Mode name | Colour temperature range
`incandescent` | 2500K to 3000K

Mode name | Colour temperature range
`tungsten` | 3000K to 3500K

Mode name | Colour temperature range
`fluorescent` | 4000K to 4700K

Mode name | Colour temperature range
`indoor` | 3000K to 5000K

Mode name | Colour temperature range
`daylight` | 5500K to 6500K

Mode name | Colour temperature range
`cloudy` | 7000K to 8500K

Mode name | Colour temperature range
`custom` | A custom range defined in the tuning file.

These values are only approximate: values could vary according to the camera tuning.

No mode fully disables AWB. Instead, you can fix colour gains with `awbgains`.

For more information on AWB modes, including how to define a custom one, see the Tuning guide for the Raspberry Pi cameras and libcamera.

## camera-software:rpicam-apps-options-reference-camera-control-options-awbgains:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > awbgains

Sets a fixed red and blue gain value to be used instead of an Auto White Balance (AWB) algorithm. Set non-zero values to disable AWB. Accepts comma-separated numeric input in the following format: `<red_gain>,<blue_gain>`

## camera-software:rpicam-apps-options-reference-camera-control-options-denoise:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > denoise

Default value: `auto`

Sets the denoising mode. Accepts the following values:

`auto`: Enables standard spatial denoise. Uses extra-fast colour denoise for video, and high-quality colour denoise for images. Enables no extra colour denoise in the preview window.

`off`: Disables spatial and colour denoise.

`cdn_off`: Disables colour denoise.

`cdn_fast`: Uses fast colour denoise.

`cdn_hq`: Uses high-quality colour denoise. Not appropriate for video/viewfinder due to reduced throughput.

Even fast colour denoise can lower framerates. High quality colour denoise significantly lowers framerates.

## camera-software:rpicam-apps-options-reference-camera-control-options-tuning-file:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > tuning-file

Specifies the camera tuning file. The tuning file allows you to control many aspects of image processing, including the Automatic Exposure/Gain Control (AEC/AGC), Auto White Balance (AWB), colour shading correction, colour processing, denoising and more. Accepts a tuning file path as input.

For more information about tuning files, see Tuning Files.

## camera-software:rpicam-apps-options-reference-camera-control-options-autofocus-mode:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > autofocus-mode

Default value: `default`

Specifies the autofocus mode. Accepts the following values:

`default`: puts the camera into continuous autofocus mode unless `lens-position` or `autofocus-on-capture` override the mode to manual

`manual`: does not move the lens at all unless manually configured with `lens-position`

`auto`: only moves the lens for an autofocus sweep when the camera starts or just before capture if `autofocus-on-capture` is also used

`continuous`: adjusts the lens position automatically as the scene changes

This option is only supported for certain camera modules.

## camera-software:rpicam-apps-options-reference-camera-control-options-autofocus-range:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > autofocus-range

Default value: `normal`

Specifies the autofocus range. Accepts the following values:

`normal`: focuses from reasonably close to infinity

`macro`: focuses only on close objects, including the closest focal distances supported by the camera

`full`: focus on the entire range, from the very closest objects to infinity

This option is only supported for certain camera modules.

## camera-software:rpicam-apps-options-reference-camera-control-options-autofocus-speed:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > autofocus-speed

Default value: `normal`

Specifies the autofocus speed. Accepts the following values:

`normal`: changes the lens position at normal speed

`fast`: changes the lens position quickly

This option is only supported for certain camera modules.

## camera-software:rpicam-apps-options-reference-camera-control-options-autofocus-window:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > autofocus-window

Specifies the autofocus window within the full field of the sensor. Accepts four decimal values, ranged 0 to 1, in the following format: `<x>,<y>,<w>,h>`. Each of these values represents a percentage of the available width and heights as a decimal between 0 and 1.

These values define the following proportions:

`<x>`: X coordinates to skip before applying autofocus

`<y>`: Y coordinates to skip before applying autofocus

`<w>`: autofocus area width

`<h>`: autofocus area height

The default value uses the middle third of the output image in both dimensions (1/9 of the total image area).

Examples:

`rpicam-hello --autofocus-window 0.25,0.25,0.5,0.5` selects exactly half of the total number of pixels cropped from the centre of the image (skips the first 25% of X coordinates, skips the first 25% of Y coordinates, uses 50% of the total image width, uses 50% of the total image height).

## camera-software:rpicam-apps-options-reference-camera-control-options-autofocus-window:002

Camera Module software and installation > rpicam-apps options reference > Camera control options > autofocus-window

`rpicam-hello --autofocus-window 0,0,0.25,0.25` selects exactly a quarter of the total number of pixels cropped from the top left of the image (skips the first 0% of X coordinates, skips the first 0% of Y coordinates, uses 25% of the image width, uses 25% of the image height).

This option is only supported for certain camera modules.

## camera-software:rpicam-apps-options-reference-camera-control-options-lens-position:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > lens-position

Default value: `default`

Moves the lens to a fixed focal distance, normally given in dioptres (units of 1 / distance in metres). Accepts the following spectrum of values:

`0.0`: moves the lens to the "infinity" position

Any other `number`: moves the lens to the 1 / `number` position. For example, the value `2.0` would focus at approximately 0.5m

`default`: move the lens to a default position which corresponds to the hyperfocal position of the lens

Lens calibration is imperfect, so different camera modules of the same model might vary.

## camera-software:rpicam-apps-options-reference-camera-control-options-verbose:001

Camera Module software and installation > rpicam-apps options reference > Camera control options > verbose

Alias: `-v`

Default value: `1`

Sets the verbosity level. Accepts the following values:

`0`: no output

`1`: normal output

`2`: verbose output

## camera-software:rpicam-apps-options-reference-output-file-options-output:001

Camera Module software and installation > rpicam-apps options reference > Output file options > output

Alias: `-o`

Sets the name of the file used to record images or video. Besides plaintext file names, accepts the following special values:

`-`: write to stdout.

`udp://` (prefix): a network address for UDP streaming.

`tcp://` (prefix): a network address for TCP streaming.

Include the `%d` directive in the file name to replace the directive with a count that increments for each opened file. This directive supports standard C format directive modifiers.

Examples:

`rpicam-vid -t 100000 --segment 10000 -o chunk%04d.h264` records a 100 second file in 10 second segments, where each file includes an incrementing four-digit counter padded with leading zeros: for example, `chunk0001.h264`, `chunk0002.h264`, etc.

`rpicam-vid -t 0 --inline -o udp://192.168.1.13:5000` streams H.264 video to network address 192.168.1.13 using UDP on port 5000.

## camera-software:rpicam-apps-options-reference-output-file-options-wrap:001

Camera Module software and installation > rpicam-apps options reference > Output file options > wrap

Sets a maximum value for the counter used by the `output` `%d` directive. The counter resets to zero after reaching this value. Accepts a numeric value.

## camera-software:rpicam-apps-options-reference-output-file-options-flush:001

Camera Module software and installation > rpicam-apps options reference > Output file options > flush

Flushes output files to disk as soon as a frame finishes writing, instead of waiting for the system to handle it. Does not accept a value.

## camera-software:rpicam-apps-options-reference-output-file-options-post-process-file:001

Camera Module software and installation > rpicam-apps options reference > Output file options > post-process-file

Specifies a JSON file that configures the post-processing applied by the imaging pipeline. This applies to camera images before they reach the application. This works similarly to the legacy `raspicam` "image effects". Accepts a file name path as input.

Post-processing is a large topic and admits the use of third-party software like OpenCV and TensorFlowLite to analyse and manipulate images. For more information, see post-processing.

## camera-software:rpicam-apps-options-reference-output-file-options-buffer-count:001

Camera Module software and installation > rpicam-apps options reference > Output file options > buffer-count

The number of buffers to allocate for still image capture or for video recording. The default value of zero lets each application choose a reasonable number for its own use case (1 for still image capture, and 6 for video recording). Increasing the number can sometimes help to reduce the number of frame drops, particularly at higher framerates.

## camera-software:rpicam-apps-options-reference-output-file-options-viewfinder-buffer-count:001

Camera Module software and installation > rpicam-apps options reference > Output file options > viewfinder-buffer-count

As the `buffer-count` option, but applies when running in preview mode (that is `rpicam-hello` or the preview, not capture, phase of `rpicam-still`).

## camera-software:rpicam-apps-options-reference-output-file-options-metadata:001

Camera Module software and installation > rpicam-apps options reference > Output file options > metadata

Save captured image metadata to a file or `-` for stdout. The fields in the metadata output will depend on the camera model in use.

See also `metadata-format`.

## camera-software:rpicam-apps-options-reference-output-file-options-metadata-format:001

Camera Module software and installation > rpicam-apps options reference > Output file options > metadata-format

Format to save the metadata in. Accepts the following values:

`txt` for text format

`json` for JSON format

In text format, each line will have the form

key=value

In JSON format, the output is a JSON object.

This option does nothing unless `--metadata` is also specified.

## camera-software:rpicam-apps-options-reference-image-options:001

Camera Module software and installation > rpicam-apps options reference > Image options

The command line options specified in this section apply only to still image output.

To pass one of the following options to an application, prefix the option name with `--`. If the option requires a value, pass the value immediately after the option name, separated by a single space. If the value contains a space, surround the value in quotes.

Some options have shorthand aliases, for example `-h` instead of `--help`. Use these shorthand aliases instead of the full option name to save space and time at the expense of readability.

## camera-software:rpicam-apps-options-reference-image-options-quality:001

Camera Module software and installation > rpicam-apps options reference > Image options > quality

Alias: `-q`

Default value: `93`

Sets the JPEG quality. Accepts a value between `1` and `100`.

## camera-software:rpicam-apps-options-reference-image-options-exif:001

Camera Module software and installation > rpicam-apps options reference > Image options > exif

Saves extra EXIF tags in the JPEG output file. Only applies to JPEG output. Because of limitations in the `libexif` library, many tags are currently (incorrectly) formatted as ASCII and print a warning in the terminal.

This option is necessary to add certain EXIF tags related to camera settings. You can add tags unrelated to camera settings to the output JPEG after recording with ExifTool.

Example: `rpicam-still -o test.jpg --exif IDO0.Artist=Someone`

## camera-software:rpicam-apps-options-reference-image-options-timelapse:001

Camera Module software and installation > rpicam-apps options reference > Image options > timelapse

Records images at the specified interval. Accepts an interval in milliseconds. Combine this setting with `timeout` to capture repeated images over time.

You can specify separate filenames for each output file using string formatting, for example, `--output test%d.jpg`.

Example: `rpicam-still -t 100000 -o test%d.jpg --timelapse 10000` captures an image every 10 seconds for 100 seconds.

## camera-software:rpicam-apps-options-reference-image-options-framestart:001

Camera Module software and installation > rpicam-apps options reference > Image options > framestart

Configures a starting value for the frame counter accessed in output file names as `%d`. Accepts an integer starting value.

## camera-software:rpicam-apps-options-reference-image-options-datetime:001

Camera Module software and installation > rpicam-apps options reference > Image options > datetime

Uses the current date and time in the output file name, in the form `MMDDhhmmss.jpg`:

`MM` = 2-digit month number

`DD` = 2-digit day number

`hh` = 2-digit 24-hour hour number

`mm` = 2-digit minute number

`ss` = 2-digit second number

Does not accept a value.

## camera-software:rpicam-apps-options-reference-image-options-timestamp:001

Camera Module software and installation > rpicam-apps options reference > Image options > timestamp

Uses the current system Unix time as the output file name. Does not accept a value.

## camera-software:rpicam-apps-options-reference-image-options-restart:001

Camera Module software and installation > rpicam-apps options reference > Image options > restart

Default value: `0`

Configures the restart marker interval for JPEG output. JPEG restart markers can help limit the impact of corruption on JPEG images, and additionally enable the use of multi-threaded JPEG encoding and decoding. Accepts an integer value.

## camera-software:rpicam-apps-options-reference-image-options-immediate:001

Camera Module software and installation > rpicam-apps options reference > Image options > immediate

Captures the image immediately when the application runs.

## camera-software:rpicam-apps-options-reference-image-options-keypress:001

Camera Module software and installation > rpicam-apps options reference > Image options > keypress

Alias: `-k`

Captures an image when the `timeout` expires or on press of the Enter key, whichever comes first. Press the `x` key, then Enter to exit without capturing. Does not accept a value.

## camera-software:rpicam-apps-options-reference-image-options-signal:001

Camera Module software and installation > rpicam-apps options reference > Image options > signal

Captures an image when the `timeout` expires or when `SIGUSR1` is received. Use `SIGUSR2` to exit without capturing. Does not accept a value.

## camera-software:rpicam-apps-options-reference-image-options-thumb:001

Camera Module software and installation > rpicam-apps options reference > Image options > thumb

Default value: `320:240:70`

Configure the dimensions and quality of the thumbnail with the following format: `<w:h:q>` (or `none`, which omits the thumbnail).

## camera-software:rpicam-apps-options-reference-image-options-encoding:001

Camera Module software and installation > rpicam-apps options reference > Image options > encoding

Alias: `-e`

Default value: `jpg`

Sets the encoder to use for image output. Accepts the following values:

`jpg` – JPEG

`png` – PNG

`bmp` – BMP

`rgb` – binary dump of uncompressed RGB pixels

`yuv420` – binary dump of uncompressed YUV420 pixels

This option always determines the encoding, overriding the extension passed to `output`.

When using the `datetime` and `timestamp` options, this option determines the output file extension.

## camera-software:rpicam-apps-options-reference-image-options-raw:001

Camera Module software and installation > rpicam-apps options reference > Image options > raw

Alias: `-r`

Saves a raw Bayer file in DNG format in addition to the output image. Replaces the output file name extension with `.dng`. You can process these standard DNG files with tools like dcraw or RawTherapee. Does not accept a value.

The image data in the raw file is exactly what came out of the sensor, with no processing from the ISP or anything else. The EXIF data saved in the file, among other things, includes:

exposure time

analogue gain (the ISO tag is 100 times the analogue gain used)

white balance gains (which are the reciprocals of the "as shot neutral" values)

the colour matrix used by the ISP

## camera-software:rpicam-apps-options-reference-image-options-latest:001

Camera Module software and installation > rpicam-apps options reference > Image options > latest

Creates a symbolic link to the most recently saved file. Accepts a symbolic link name as input.

## camera-software:rpicam-apps-options-reference-image-options-autofocus-on-capture:001

Camera Module software and installation > rpicam-apps options reference > Image options > autofocus-on-capture

If set, runs an autofocus cycle just before capturing an image. Interacts with the following `autofocus_mode` values:

`default` or `manual`: only runs the capture-time autofocus cycle.

`auto`: runs an additional autofocus cycle when the preview window loads.

`continuous`: ignores this option, instead continually focusing throughout the preview.

Does not require a value, but you can pass `1` to enable and `0` to disable. Not passing a value is equivalent to passing `1`.

Only supported by some camera modules (such as the Raspberry Pi Camera Module 3).

## camera-software:rpicam-apps-options-reference-video-options:001

Camera Module software and installation > rpicam-apps options reference > Video options

The command line options specified in this section apply only to video output.

To pass one of the following options to an application, prefix the option name with `--`. If the option requires a value, pass the value immediately after the option name, separated by a single space. If the value contains a space, surround the value in quotes.

Some options have shorthand aliases, for example `-h` instead of `--help`. Use these shorthand aliases instead of the full option name to save space and time at the expense of readability.

## camera-software:rpicam-apps-options-reference-video-options-quality:001

Camera Module software and installation > rpicam-apps options reference > Video options > quality

Alias: `-q`

Default value: `50`

Accepts an MJPEG quality level between 1 and 100. Only applies to videos encoded in the MJPEG format.

## camera-software:rpicam-apps-options-reference-video-options-bitrate:001

Camera Module software and installation > rpicam-apps options reference > Video options > bitrate

Alias: `-b`

Controls the target bitrate used by the H.264 encoder in bits per second. Only applies to videos encoded in the H.264 format. Impacts the size of the output video.

Example: `rpicam-vid -b 10000000 --width 1920 --height 1080 -o test.h264`

## camera-software:rpicam-apps-options-reference-video-options-intra:001

Camera Module software and installation > rpicam-apps options reference > Video options > intra

Alias: `-g`

Default value: `60`

Sets the frequency of Iframes (intra frames) in the H.264 bitstream. Accepts a number of frames. Only applies to videos encoded in the H.264 format.

## camera-software:rpicam-apps-options-reference-video-options-profile:001

Camera Module software and installation > rpicam-apps options reference > Video options > profile

Sets the H.264 profile. Accepts the following values:

`baseline`

`main`

`high`

Only applies to videos encoded in the H.264 format.

## camera-software:rpicam-apps-options-reference-video-options-level:001

Camera Module software and installation > rpicam-apps options reference > Video options > level

Sets the H.264 level. Accepts the following values:

`4`

`4.1`

`4.2`

Only applies to videos encoded in the H.264 format.

## camera-software:rpicam-apps-options-reference-video-options-codec:001

Camera Module software and installation > rpicam-apps options reference > Video options > codec

Sets the encoder to use for video output. Accepts the following values:

`h264` – use H.264 encoder (the default)

`mjpeg` – use MJPEG encoder

`yuv420` – output uncompressed YUV420 frames.

`libav` – use the libav backend to encode audio and video (for more information, see `libav`)

## camera-software:rpicam-apps-options-reference-video-options-save-pts:001

Camera Module software and installation > rpicam-apps options reference > Video options > save-pts

Warning | Raspberry Pi 5 does not support the `save-pts` option. Use `libav` to automatically generate timestamps for container formats instead.

Enables frame timestamp output, which allow you to convert the bitstream into a container format using a tool like `mkvmerge`. Accepts a plaintext file name for the timestamp output file.

Example: `rpicam-vid -o test.h264 --save-pts timestamps.txt`

You can then use the following command to generate an MKV container file from the bitstream and timestamps file:

$ mkvmerge -o test.mkv --timecodes 0:timestamps.txt test.h264

## camera-software:rpicam-apps-options-reference-video-options-keypress:001

Camera Module software and installation > rpicam-apps options reference > Video options > keypress

Alias: `-k`

Allows the CLI to enable and disable video output using the Enter key. Always starts in the recording state unless specified otherwise with `initial`. Type the `x` key and press Enter to exit. Does not accept a value.

## camera-software:rpicam-apps-options-reference-video-options-signal:001

Camera Module software and installation > rpicam-apps options reference > Video options > signal

Alias: `-s`

Allows the CLI to enable and disable video output using `SIGUSR1`. Use `SIGUSR2` to exit. Always starts in the recording state unless specified otherwise with `initial`. Does not accept a value.

## camera-software:rpicam-apps-options-reference-video-options-initial:001

Camera Module software and installation > rpicam-apps options reference > Video options > initial

Default value: `record`

Specifies whether to start the application with video output enabled or disabled. Accepts the following values:

`record`: Starts with video output enabled.

`pause`: Starts with video output disabled.

Use this option with either `keypress` or `signal` to toggle between the two states.

## camera-software:rpicam-apps-options-reference-video-options-split:001

Camera Module software and installation > rpicam-apps options reference > Video options > split

When toggling recording with `keypress` or `signal`, writes the video output from separate recording sessions into separate files. Does not accept a value. Unless combined with `output` to specify unique names for each file, overwrites each time it writes a file.

## camera-software:rpicam-apps-options-reference-video-options-segment:001

Camera Module software and installation > rpicam-apps options reference > Video options > segment

Cuts video output into multiple files of the passed duration. Accepts a duration in milliseconds. If passed a very small duration (for instance, `1`), records each frame to a separate output file to simulate burst capture.

You can specify separate filenames for each file using string formatting, for example, `--output test%04d.h264`.

## camera-software:rpicam-apps-options-reference-video-options-circular:001

Camera Module software and installation > rpicam-apps options reference > Video options > circular

Default value: `4`

Writes video recording into a circular buffer in memory. When the application quits, records the circular buffer to disk. Accepts an optional size in megabytes.

## camera-software:rpicam-apps-options-reference-video-options-inline:001

Camera Module software and installation > rpicam-apps options reference > Video options > inline

Writes a sequence header in every Iframe (intra frame). This can help clients decode the video sequence from any point in the video, instead of just the beginning. Recommended with `segment`, `split`, `circular`, and streaming options.

Only applies to videos encoded in the H.264 format. Does not accept a value.

## camera-software:rpicam-apps-options-reference-video-options-listen:001

Camera Module software and installation > rpicam-apps options reference > Video options > listen

Waits for an incoming client connection before encoding video. Intended for network streaming over TCP/IP. Does not accept a value.

## camera-software:rpicam-apps-options-reference-video-options-frames:001

Camera Module software and installation > rpicam-apps options reference > Video options > frames

Records exactly the specified number of frames. Any non-zero value overrides `timeout`. Accepts a non-zero integer.

## camera-software:rpicam-apps-options-reference-video-options-framerate:001

Camera Module software and installation > rpicam-apps options reference > Video options > framerate

Records exactly the specified framerate. Accepts a non-zero integer.

## camera-software:rpicam-apps-options-reference-video-options-low-latency:001

Camera Module software and installation > rpicam-apps options reference > Video options > low-latency

On a Raspberry Pi 5, the `--low-latency` option reduces the encoding latency, which might be beneficial for real-time streaming applications, in return for (slightly) less good coding efficiency (for example, B frames and arithmetic coding will no longer be used).

## camera-software:rpicam-apps-options-reference-video-options-sync:001

Camera Module software and installation > rpicam-apps options reference > Video options > sync

Run the camera in software synchronisation mode, where multiple cameras synchronise frames to the same moment in time. The `sync` mode can be set to either `client` or `server`. For more information, see how software synchronisation works.

## camera-software:rpicam-apps-options-reference-libav-options:001

Camera Module software and installation > rpicam-apps options reference > libav options

The command line options specified in this section apply only to `libav` video backend.

To enable the `libav` backend, pass the `codec` option the value `libav`.

To pass one of the following options to an application, prefix the option name with `--`. If the option requires a value, pass the value immediately after the option name, separated by a single space. If the value contains a space, surround the value in quotes.

Some options have shorthand aliases, for example `-h` instead of `--help`. Use these shorthand aliases instead of the full option name to save space and time at the expense of readability.

## camera-software:rpicam-apps-options-reference-libav-options-libav-format:001

Camera Module software and installation > rpicam-apps options reference > libav options > libav-format

Sets the `libav` output format. Accepts the following values:

`mkv` encoding

`mp4` encoding

`avi` encoding

`h264` streaming

`mpegts` streaming

If you do not provide this option, the file extension passed to the `output` option determines the file format.

## camera-software:rpicam-apps-options-reference-libav-options-libav-audio:001

Camera Module software and installation > rpicam-apps options reference > libav options > libav-audio

Enables audio recording. When enabled, you must also specify an `audio-codec`. Does not accept a value.

## camera-software:rpicam-apps-options-reference-libav-options-audio-codec:001

Camera Module software and installation > rpicam-apps options reference > libav options > audio-codec

Default value: `aac`

Selects an audio codec for output. For a list of available codecs, run `ffmpeg -codecs`.

## camera-software:rpicam-apps-options-reference-libav-options-audio-bitrate:001

Camera Module software and installation > rpicam-apps options reference > libav options > audio-bitrate

Sets the bitrate for audio encoding in bits per second. Accepts numeric input.

Example: `rpicam-vid --codec libav -o test.mp4 --audio_codec mp2 --audio-bitrate 16384` (Records audio at 16 kilobits/sec with the mp2 codec)

## camera-software:rpicam-apps-options-reference-libav-options-audio-samplerate:001

Camera Module software and installation > rpicam-apps options reference > libav options > audio-samplerate

Default value: `0`

Sets the audio sampling rate in Hz. Accepts numeric input. `0` uses the input sample rate.

## camera-software:rpicam-apps-options-reference-libav-options-audio-device:001

Camera Module software and installation > rpicam-apps options reference > libav options > audio-device

Select an ALSA input device for audio recording. For a list of available devices, run the following command:

$ pactl list | grep -A2 'Source #' | grep 'Name: '

You should see output similar to the following:

Name: alsa_output.platform-bcm2835_audio.analog-stereo.monitor
Name: alsa_output.platform-fef00700.hdmi.hdmi-stereo.monitor
Name: alsa_output.usb-GN_Netcom_A_S_Jabra_EVOLVE_LINK_000736B1214E0A-00.analog-stereo.monitor
Name: alsa_input.usb-GN_Netcom_A_S_Jabra_EVOLVE_LINK_000736B1214E0A-00.mono-fallback

## camera-software:rpicam-apps-options-reference-libav-options-av-sync:001

Camera Module software and installation > rpicam-apps options reference > libav options > av-sync

Shifts the audio sample timestamp by a value in microseconds. Accepts positive and negative numeric values.

## camera-software:rpicam-apps-options-reference-detection-options:001

Camera Module software and installation > rpicam-apps options reference > Detection options

The command line options specified in this section apply only to object detection using `rpicam-detect`.

To pass one of the following options to `rpicam-detect`, prefix the option name with `--`. If the option requires a value, pass the value immediately after the option name, separated by a single space. If the value contains a space, surround the value in quotes.

Some options have shorthand aliases, for example `-h` instead of `--help`. Use these shorthand aliases instead of the full option name to save space and time at the expense of readability.

## camera-software:rpicam-apps-options-reference-detection-options-object:001

Camera Module software and installation > rpicam-apps options reference > Detection options > object

Detects objects with the given name, sourced from the model’s label file. Accepts a plaintext file name as input.

## camera-software:rpicam-apps-options-reference-detection-options-gap:001

Camera Module software and installation > rpicam-apps options reference > Detection options > gap

Wait at least this many frames between captures. Accepts numeric values.

