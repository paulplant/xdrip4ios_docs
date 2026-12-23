# Libre 2 and Libre 2 Plus

In this page, we will go through how to connect a Libre 2 or a Libre 2 Plus directly to xDrip4iOS. You don't need a transmitter or any other device.

## How does it work?

You scan the sensor **once** with your iPhone. This scan gives xDrip4iOS the information that it needs to connect by Bluetooth. After that, a new reading arrives automatically **every minute** and you don't need to scan again.

## Supported regions

There are two generations of this sensor and it depends on where you bought it:

| | Gen 1 | Gen 2 |
| --- | --- | --- |
| Where it is sold | Europe | United States, Canada, Australia and Latin America |
| Can you scan it with xDrip4iOS? | Yes | Yes, with version 7.4.0 or newer |
| Limits | None | See [Gen 2 differences](#gen-2-differences) |

You don't have to choose the generation, because the app will recognise the sensor when you scan it. You can check it later in **Devices**, under **Security generation** and **Sensor region**.

If the app says that it doesn't recognise your sensor, it is not compatible. Scanning it again will not help.

## Before you connect

- You need an iPhone with **NFC**. An iPad can't scan the sensor.
- Select **Master** in **Settings > Data Source**.
- If you have a **Gen 2** sensor, you need the internet for the first scan.
- **Disable the Bluetooth permission of the Libre app.** See below.

### Disable the Bluetooth permission of the Libre app

If the Libre app is installed on your iPhone, it will try to "steal" the connection from xDrip4iOS. The sensor can only talk to one app at a time.

1. Open your iPhone **Settings**.
2. Find the Libre app.
3. Disable **Bluetooth**.

This is not optional! You must do it, even if you never open the Libre app. Leave it disabled for as long as you use xDrip4iOS.

!!! warning
    When you do this, the Libre app stops receiving readings by Bluetooth. Its alarms will no longer work, and people who follow you with LibreLinkUp will not get your readings in real time. Set up your [alarms](../use/alertsAndNotifications.md) and [sharing](../use/sharingAndServices.md) in xDrip4iOS instead.

## Scan and connect

1. Open **Devices > + > CGM** and select **Libre 2/2 Plus**.
2. Select **Start a new sensor** or **Connect a running sensor**.
3. Select **Scan Sensor with NFC**.
4. Hold the **top** of the iPhone against the sensor. Don't move it until it stops vibrating.
5. Put the iPhone down next to you and don't use other apps for a few minutes.
6. Check that there is a new reading on **Home**.

A good scan does not mean that you have a reading yet. You will see **Waiting...** until the first one arrives by Bluetooth.

If the scan fails, take off the phone case and try again. The NFC antenna is at the very top of the iPhone, so move that part slowly around the sensor.

### If you start a new sensor

A new sensor needs **60 minutes** to warm up. There will be no readings during this time.

!!! note
    If you want to be able to use the Libre app as well, for example to scan the sensor from time to time, start the sensor with the **Libre app** first. Then connect to it in xDrip4iOS with **Connect a running sensor**.

### Using a sensor that is already running

You can connect a sensor that was started with the Libre app. It will not be restarted and you will not lose any days.

## Change to a new sensor

1. Take off the old sensor and put on the new one.
2. In **Devices**, select the old sensor and then **Disconnect** or **Stop Scanning**.
3. Add the new sensor as a new CGM, in the same way as before.
4. When the new one is working, you can delete the old one from the list.

If the app connects to the old sensor by mistake, it will tell you. This only happens if the old sensor is still active and close to the iPhone.

## Gen 2 differences

If you have a Gen 2 sensor, these are the limits of version 7.4.0:

| Feature | Does it work? |
| --- | --- |
| Alarms, charts, statistics and widgets | Yes |
| Upload to Nightscout | Yes |
| Dexcom Share, Apple Health, Calendar Share and OS-AID Share | **No**, the readings are not sent |
| The Watch app | Yes, but only with the readings from the iPhone |
| [Direct to Watch](../display/directToWatch.md) | **No** |
| Change the **Algorithm Type** | **No**, it always uses the calculation of the sensor |

### Gen 2 credentials

To connect to a Gen 2 sensor, the app needs to download a small file that we call the *credentials*. This is done automatically during the first scan. After that, you don't need the internet to receive readings.

If the download fails, check your internet connection and scan again.

You can also download them before you put on the sensor. Open **Settings > Advanced Settings > Libre 2 Gen 2 Credentials** and select **Download Latest Credentials**. This is a good idea if you are going to travel.

Do **not** change the **Fallback Download URL** unless we ask you to.

## Using CamAPS

If CamAPS is using your Libre 2, xDrip4iOS **can't** connect to it. There is no setting that can change this. Please don't disable the Bluetooth permission of CamAPS, because it needs the sensor to control your insulin.

See [Using xDrip4iOS with CamAPS](camAPS.md).

## Sensor detection and duration

| Sensor | How long it lasts |
| --- | --- |
| Libre 2 | 14 days |
| Libre 2 Plus | 15 days |

xDrip4iOS recognises which one you have and shows the correct end date. When the time is over, the sensor stops and it can't be started again.

## Calibration options

With a **Gen 1** sensor, you can choose how the glucose value is calculated. Select the sensor in **Devices** and then **Algorithm Type**.

| Option | How it works | Who should use it |
| --- | --- | --- |
| **Native Algorithm** | It is fully automatic and you don't need to calibrate | Most people |
| **xDrip Algorithm** | You calibrate it with your blood glucose meter | People who find that the native values are often wrong **and** who are happy to calibrate |

If you choose the **xDrip Algorithm**, the app will ask for a first calibration. You will not see any values until you do it. Please read [When calibration is available](../use/sensor.md#when-calibration-is-available) first, because a bad calibration gives bad values.

**Calibration Type** should stay on **Standard**. **Multi-point** is only for advanced users and it can give dangerous results if it's not done correctly.

## If readings stop

1. Is Bluetooth switched on?
2. Is the Bluetooth permission of the Libre app still disabled? It could have changed if you deleted the app and installed it again.
3. Is the sensor still active? Check the end date in **Devices**.
4. Keep the iPhone next to the sensor for 10 minutes.

Only scan the sensor again if xDrip4iOS asks you to. If it still doesn't work, go to [No readings or disconnections](../troubleshoot/connectionProblems.md).
