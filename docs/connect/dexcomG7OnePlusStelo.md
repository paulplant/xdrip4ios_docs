# Dexcom G7, ONE+, and Stelo

In this page, we will go through how to connect a Dexcom G7, ONE+ or Stelo to xDrip4iOS.

If you have a **G6** or a **ONE** without the plus sign, go to [Dexcom G6 and ONE](dexcomG5G6One.md).

## How does it work?

The sensor and the transmitter are in one piece, so everything is new each time that you change it. This means that you must **add the new sensor** to xDrip4iOS every time.

You will receive a new reading every 5 minutes. The warm-up takes about 30 minutes and it starts by itself when you put the sensor on.

## Choose a connection mode

Ask yourself: **do I want to keep using the Dexcom app or CamAPS with this sensor?**

- If **not**, choose **Primary Mode**.
- If **yes**, choose **Coexistence Mode**.

![Dexcom G7 Connection Mode screen before either option is selected](../img/screenshots/ios/dexcom-g7-connection-mode.png)

| | Primary Mode | Coexistence Mode |
| --- | --- | --- |
| Who controls the sensor | xDrip4iOS | The Dexcom app or CamAPS |
| The other app must be... | **closed**, or without Bluetooth permission | **running** and receiving readings |
| Pairing code needed in xDrip4iOS | **Yes** | No |
| Dexcom Clarity gets your data | No | Yes, from the Dexcom app |
| [Direct to Watch](../display/directToWatch.md) | Yes | No |
| If the other app stops | Nothing happens | **xDrip4iOS also stops** |

If you have never used the Dexcom app, or if you are not sure, **Primary Mode** is the easiest because you don't depend on another app.

You can't change the mode of a sensor after you have added it. If you need to change it, delete the sensor from xDrip4iOS and add it again. This does not stop or restart your sensor.

## Connect in Primary Mode

xDrip4iOS connects directly to the sensor.

![Primary Mode connects xDrip4iOS directly to the Dexcom sensor](../img/screenshots/ios/dexcom-connection-primary.png)

Firstly, make sure that no other app is using the sensor. In your iPhone Settings, find the Dexcom app and disable its Bluetooth permission. If you don't use that app any more, you can also delete it.

You will need the **four-digit pairing code** that is printed on the applicator. Don't throw the applicator away!

1. Open **Devices > + > CGM** and select **Dexcom G7/ONE+/Stelo**.
2. Select **Primary Mode**.
3. Select **Scan with Camera** to read the label, or **Choose Photo** if you have a photo of it. You can also select **Manually Enter Code**.
4. Check that the code is correct and select **Continue**.
5. When the app asks for the Bluetooth name, **leave it empty**. The app will find the sensor for you.
6. On the device screen, select **Scan**.
7. Leave the iPhone next to you for up to 10 minutes.
8. Check that there is a new reading on **Home**.

![Choose how to enter the G7 four-digit pairing code](../img/screenshots/ios/dexcom-g7-sensor-code-options.png)

![Transmitter ID setup with the Bluetooth name left empty](../img/screenshots/ios/dexcom-g7-transmitter-id.png)

*The grey text is only an example. Leave the field empty.*

![Dexcom G7 device screen with the Scan button](../img/screenshots/ios/dexcom-g7-device-not-scanning.png)

!!! tip
    Take a photo of the applicator label before you throw it away. You will need the code again if you have to add the sensor again, or if you want to use Direct to Watch.

### If the sensor isn't found

If there are other Dexcom sensors close to you, for example somebody else in your family, the app might not find the correct one.

Look in your iPhone **Settings > Bluetooth** for a name that starts with `DX`. Then add the sensor again and enter this name instead of leaving it empty. This name is **not** the pairing code.

## Connect in Coexistence Mode

The other app controls the sensor and xDrip4iOS listens to the same readings.

![Coexistence Mode receives the connection shared by another app](../img/screenshots/ios/dexcom-connection-coexistence.png)

1. Start the sensor in the Dexcom app or CamAPS.
2. Check that the other app has a recent reading. Don't continue until it does.
3. In xDrip4iOS, open **Devices > + > CGM** and select **Dexcom G7/ONE+/Stelo**.
4. Select **Coexistence Mode**.
5. Leave the Bluetooth name empty.
6. On the device screen, select **Scan** and wait for up to 10 minutes.

!!! important
    Don't force-close the other app and don't remove its Bluetooth permission. If it doesn't get readings, xDrip4iOS doesn't get them either.

If you use CamAPS, read [Using xDrip4iOS with CamAPS](camAPS.md).

## Understanding the connection status

The sensor connects for a few seconds every 5 minutes, sends the reading and then disconnects. This means that you will nearly always see a green **Waiting...**. This is normal, so please don't delete the sensor.

**Connecting** means that it has never connected since you added it.

## Sensor start and status

The sensor starts by itself, so xDrip4iOS does not have a start or stop button for this type.

A new sensor can show **Waiting for Sensor Start** and then **Warming Up**. If your sensor was already running when you added it, the app will show its real start time.

| Sensor | How long it lasts |
| --- | --- |
| G7 and ONE+ | 10 days, plus 12 extra hours to give you time to change it |
| Stelo and the 15-day G7 | 15 days, plus 12 extra hours |

xDrip4iOS can remind you before the sensor ends. See [Sensor expiry reminders](../use/alertsAndNotifications.md#sensor-expiry-reminders).

### Change to a new sensor

1. Take off the old sensor.
2. Put on the new one.
3. In **Devices**, delete the old sensor or disconnect it. Your readings are kept.
4. Add the new sensor, in the same way as before.

## 15-day G7 sensors

If your G7 is the **15-day** version, check that **15 Day Sensor** is enabled in the device screen. A Stelo is recognised automatically.

Only enable this if it says 15 days on the box. It changes the dates and reminders in the app, but it does **not** make a 10-day sensor last for longer.

## Bluetooth Channel

**Most people never need to change this.**

The sensor has three "doors" for different devices, which are called Bluetooth *slots* or channels. Only one device can use each slot.

- `Slot 2: Mobile App (Default)` is the normal one for a phone.
- `Slot 1: Receiver or Pump` is for a Dexcom receiver or a pump. **Do not** use it if you have one of these, because you could block it.
- `Slot 3: Smart Watch` is for a watch. If you use [Direct to Watch](../display/directToWatch.md), leave it for your Apple Watch.

You will find it in the device screen, but only in **Primary Mode**. In **Coexistence Mode** the other app decides.

If your readings stop after you change it, go back to `Slot 2: Mobile App (Default)`.

## Sensor information

If you scanned the label, you can see the **Sensor Code**, **Sensor Serial Number**, **Manufacture Date** and **Expiry Date** in the **Sensor** screen. You will need the serial number if you have to contact Dexcom about a sensor that failed.

The device screen also shows the battery, the signal and [Read Success](../use/devices.md#percentage-of-readings-received).

## Calibration

These sensors are calibrated in the factory, so you **don't need to calibrate them**.

If the values of your **G7** or **ONE+** are always different from your blood glucose meter, you can send a calibration if the sensor allows it. Only do it when your glucose is stable, with clean and dry hands.

The app will show you if the calibration is waiting, sent, completed or rejected. The sensor can reject it, for example if the value is too different. Wait until it has finished before you try again.

!!! warning "Stelo"
    A Stelo can say that it has accepted a calibration without changing its readings. **Don't calibrate a Stelo.**

If the values are only a little different, you could also use [Glucose Adjustments](../use/glucoseAdjustments.md).

## Battery information

The device screen shows **Voltage A** and **Voltage B**. Select **Voltage B** to see [Battery History](../use/devices.md#battery-history).

You don't have to charge or replace anything, because the battery is part of the sensor.

## Missing readings after a short gap

If you leave your iPhone in another room, the sensor keeps the readings and sends them when you come back. xDrip4iOS can recover up to the last **6 hours**.

When this happens, wait for one or two more readings before you worry about a gap in the chart.

## Using a heartbeat instead of direct CGM

You will also see `Dexcom G7/ONE+/Stelo` in the **Follower Heartbeat** list. This is something different. It is only for followers and it does not give you any readings. See [Follower Heartbeat devices](followerHeartbeat.md).

## If it doesn't work

- Is the pairing code from **this** sensor? Every sensor has a different one.
- In **Primary Mode**, is the Dexcom app still connected, on this phone or on another one?
- In **Coexistence Mode**, does the other app have a recent reading?
- Did you delete the old sensor from **Devices**?

If there are still no readings, go to [No readings or disconnections](../troubleshoot/connectionProblems.md).
