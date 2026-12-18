# Camera Module 2

## camera-module-2:camera-module-2:001

Camera Module 2 > Camera Module 2

This 8-megapixel camera has a resolution of 3280 × 2464 pixels. It has adjustable focus and can record an exposure time of up to 11.76 seconds.

## camera-module-2:variants:001

Camera Module 2 > Variants

Camera Module 2 is available in the following variants:

Standard. This version captures visible light only; infrared light is filtered out.

NoIR. This version doesn’t have an infrared filter; it captures both visible light and infrared light.

For detailed information about the hardware characteristics and capabilities of this camera, see the hardware specifications.

## camera-module-2:sensor-change:001

Camera Module 2 > Sensor change

Camera Module 2s manufactured before November 2026 use the Sony IMX219 sensor. Camera modules manufactured from November 2026 use the Sony IMX355 sensor.

The IMX355 sensor offers the same 8-megapixel resolution as the IMX219, but benefits from improved tuning algorithms that provide better colour reproduction.

## camera-module-2:sensor-change-identifying-the-sensor:001

Camera Module 2 > Sensor change > Identifying the sensor

`IMX355` is printed on the silkscreen of Camera Module 2s that have that sensor installed. You can also use the Terminal to determine which sensor your camera module uses:

Open the Terminal.

Run the following command:

rpicam-hello --list-cameras

The terminal returns a list of connected cameras, including the sensor type. For example:

Available cameras----------------0 : imx355 [3280x2464 10-bit RGGB]

## camera-module-2:sensor-change-updating-your-linux-driver:001

Camera Module 2 > Sensor change > Updating your Linux driver

If you experience any issues running a new Camera Module 2 with the IMX355 sensor, perform a full update from the Terminal:

Open the Terminal.

Run the following commands:

sudo apt update
sudo apt full-upgrade
sudo reboot

