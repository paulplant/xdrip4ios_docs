# Sensor

In this screen, you can see how long your sensor will last, start or stop it, and calibrate it. Select the sensor button at the top of **Home** to open it.

![Sensor panel when no CGM transmitter is connected](../img/screenshots/ios/sensor-no-transmitter.png)

If you see this message, you don't have a sensor connected yet. See [Add a direct CGM device](../connect/cgm.md).

If you are a **follower**, you can't start, stop or calibrate the sensor from here. It must be done on the phone of the person who wears it.

## What can I do with my sensor?

| Sensor | Start and stop | Calibrate |
| --- | --- | --- |
| Dexcom G6 and ONE, in **Primary Mode** | Yes | Yes, but you don't need to if you use the code |
| Dexcom G7, ONE+ and Stelo | No, it starts by itself | Only if the sensor allows it. Not recommended for a Stelo. |
| Any Dexcom in **Coexistence Mode** | In the other app | See the page of your sensor |
| Libre 2 | You start it with an NFC scan | Only with the **xDrip Algorithm** |
| Libre 3 | You start it with an NFC scan | No |
| MiaoMiao and Bubble | With the Libre app or reader | Only with the **xDrip Algorithm** |
| Medtrum | In the Medtrum app | In the Medtrum app |

If you don't see a button, your sensor doesn't allow it.

## Start a sensor

These steps are for a Dexcom G6 or ONE in **Primary Mode**. For the others, go to the page of [your sensor](../connect/cgm.md#device-specific-setup).

1. Put on the sensor and clip in the transmitter.
2. Select **Start Sensor**.
3. Enter the time when you put it on.
4. Enter the four-digit code of the sensor or scan the label.
5. Confirm.
6. Wait for the warm-up, which takes 2 hours.

!!! warning
    Use the code from **this** sensor. If you use another one, the readings can be wrong.

If the sensor is **already running**, don't start it again. Select **Use Without Code** and the app will find it. See [Connecting to a sensor session that is already running](../connect/dexcomG5G6One.md#connecting-to-a-sensor-session-that-is-already-running).

If you see **Transmitter Expired**, the transmitter is too old to start a new sensor and you need another one.

### Scan a Dexcom G6 sensor label

You have four options to enter the code:

| Option | When to use it |
| --- | --- |
| **Scan with Camera** | You have the label in front of you. Point the camera at the small square code. |
| **Choose Photo** | You took a photo of the label |
| **Manually Enter Code** | You prefer to type the four numbers |
| **Use Without Code** | You don't have the code, or the sensor is already running |

If you scan it, the app also saves the lot number and the serial number. You will need these if the sensor fails and you ask Dexcom for a new one.

If you start a new sensor without a code, you will have to calibrate it.

### Scan a Dexcom G7 applicator

You do this when you add the sensor in **Primary Mode**. See [Dexcom G7, ONE+ and Stelo](../connect/dexcomG7OnePlusStelo.md#connect-in-primary-mode).

## Stop a sensor

Only select **Stop Sensor** if you are going to take it off. **You can't undo this**, and with some sensors you will not be able to use it again.

If you only want to disconnect it from the app, use the [Devices](devices.md) tab.

## When calibration is available

Calibrating means that you tell the app the value from your blood glucose meter, so that it can correct the sensor.

**Most people don't need to calibrate.** The Libre and Dexcom sensors are calibrated in the factory. You only have to do it if:

- you use the **xDrip Algorithm** with a Libre, or
- you started a Dexcom G6 **without a code**, or
- the values of your sensor are always different from your meter and your sensor allows it.

### When is a good moment?

This is really important. **A bad calibration is worse than no calibration.**

| Good moment | Bad moment |
| --- | --- |
| The arrow is flat and the glucose hasn't changed much in the last 20 minutes | Your glucose is rising or falling |
| Before a meal | After a meal, or after you inject insulin or exercise |
| Your glucose is in range | You are having a low |
| The sensor has been on for more than one day | The first hours of a new sensor |

### How to do it

1. Wash your hands with water and dry them. A little sugar on your finger can change the result a lot.
2. Check your glucose with a good meter. If the result surprises you, do it again.
3. Open **Sensor** and select **Calibrate**.
4. Enter the value straight away.
5. Look at the advice from the app. It checks if your glucose is stable and tells you if it's a good moment.
6. Confirm.

If the app says that the difference with the sensor is very big, **don't ignore it**. Wash your hands and repeat the test, or wait for a better moment.

Never use the value of another sensor to calibrate.

### If you use the xDrip Algorithm

- The app will ask you for the first calibration. You will not see any values until you do it.
- After that, calibrate once or twice per day at a good moment. More is not better.
- If you make a mistake, open **Calibration Details** to see all of your calibrations.

### If you use a Dexcom

- A G6 without a code asks for **two** calibrations at the start. The app fills in the first value again for the second one, so check that it is correct.
- With a G7 or ONE+, the app shows if the calibration has been accepted. If you see **Calibration not permitted**, the sensor doesn't allow it now.

## Algorithm and Calibration Type

You will find these options in [Devices](devices.md) if your sensor has them.

- **Native Algorithm** uses the value from the sensor. It is the best option for most people.
- **xDrip Algorithm** calculates the value in the app and you must calibrate it.
- **Standard** is the normal type of calibration.
- **Multi-point** is only for advanced users. It can give dangerous results if it's not done correctly.

## Sensor Noise

A good sensor makes a smooth line on the chart. If the line jumps up and down all the time, we call it **noise**.

![Noise History with current 30-minute, 4-hour, and 12-hour measurements and a 7-day chart](../img/screenshots/ios/noise-history-populated.jpg)

| Status | What it means |
| --- | --- |
| **Collecting data** | There aren't enough readings yet |
| **Low** | The sensor is working well |
| **Elevated** | There is some noise. Keep an eye on it. |
| **Very High** | The values could be wrong. Check with your meter. |
| **Extreme** | Don't trust the values. You might have to change the sensor. |

You can see it for the last 30 minutes, 4 hours and 12 hours. If only the first one is high, it could be something temporary. If all of them are high, the sensor isn't working well.

Select it to open **Noise History** and see all of the days of your sensor.

### Why is my sensor noisy?

- It is the first day. This is common and it normally gets better.
- You are lying on it. The pressure stops the fluid from moving and you can see a **false low**. It goes away when you move.
- It is in the last days of its life.
- It is loose or you have hit it.
- You are dehydrated.

A low noise doesn't mean that the glucose is correct. A sensor can make a very smooth line and still be wrong.

With **Sensor Sensitivity**, you can choose if the app tells you earlier (**Sensitive**) or later (**Permissive**). It doesn't change your readings.

## Sensor health warnings

xDrip4iOS will show a warning on **Home** if it thinks that something is wrong with the sensor.

![Home showing a Very High Sensor Noise warning](../img/screenshots/ios/sensor-health-warning-noise-test.png)

| Warning | What to do |
| --- | --- |
| There has been a lot of noise for a long time | Check with your meter. If it doesn't get better, change the sensor. |
| The value hasn't changed for 30 minutes | Check with your meter. It's not normal for a sensor to always give the same value. |
| Temporary sensor issue | Wait. It normally comes back by itself. Don't take off the sensor. |
| The sensor has failed | Change it. Ask the maker for a new one. |
| The transmitter has failed | Change the transmitter. |

You can also receive a notification. See [Sensor Health Warnings](alertsAndNotifications.md#sensor-health-warnings).

## Sensor lifetime on Home

On **Home**, you can see how long the sensor has been on, or how long it has left. Choose **Elapsed** or **Remaining** in **Settings > General > Home Screen > Sensor Lifetime**.

If you want a reminder before it ends, see [Sensor expiry reminders](alertsAndNotifications.md#sensor-expiry-reminders).
