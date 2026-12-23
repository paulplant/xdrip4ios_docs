# Add a direct CGM device

In this page, we will go through how to connect your sensor to xDrip4iOS, so that the app receives your glucose readings in real time by Bluetooth. This is called **Master** mode.

If you want to see the readings of another person, go to [Follower mode](follower.md) instead.

## Before you add a device

Check these things first:

- Is your sensor in the list of [compatible sensors](../index.md#compatible-sensors)?
- Have you selected **Master** in **Settings > Data Source**?
- Have you chosen your units in **Settings > General**?
- Is Bluetooth switched on, and does xDrip4iOS have [permission](../getting-started/permissions.md) to use it?
- Is your iPhone close to the sensor?

If **yes**, then let's continue.

!!! warning
    **Do not** try to connect to your sensor from the Bluetooth menu in your iPhone Settings. You must **only** connect it from inside xDrip4iOS.

## Add the device

1. Open the **Devices** tab and select the **+** button.
2. Select **CGM** and choose your sensor.
3. Follow the instructions on the screen. Depending on the sensor, you will need to scan it, or to enter a code or a transmitter ID.
4. If you see a **Scan** button on the device screen, select it.
5. Leave the iPhone next to you, without touching it, for up to 10 minutes.
6. Go to **Home** and check that there is a new reading.

![The CGM families available from Devices](../img/screenshots/ios/cgm-types.png)

You can only have **one** CGM connected at a time. If you already have another one, the app will ask you to disconnect it first.

## Device-specific setup

Each sensor is a little different, so please read the page for yours:

| Your sensor | What you will need |
| --- | --- |
| [Dexcom G6 and ONE](dexcomG5G6One.md) | The transmitter ID, which has 6 characters |
| [Dexcom G7, ONE+ and Stelo](dexcomG7OnePlusStelo.md) | The 4-digit code on the applicator, but only in **Primary Mode** |
| [Libre 2 and Libre 2 Plus](libre2.md) | An iPhone with NFC to scan the sensor |
| [Libre 3 and Libre 3 Plus](libre3.md) | An iPhone with NFC, and sometimes your Receiver ID |
| [Libre with a MiaoMiao or Bubble](libreTransmitters.md) | The transmitter, fully charged |
| [Medtrum Nano Pump](medtrum.md) | The EasyPatch app, connected and running |

If you use CamAPS, read [Using xDrip4iOS with CamAPS](camAPS.md) before you do anything.

## My sensor is already running. Do I need a new one?

**No.** You can connect a sensor that is already started. It will not be restarted, you will not lose any days and there is no new warm-up.

## Connection status

Select your sensor in the **Devices** tab to see its status.

| Status | What it means |
| --- | --- |
| **Not Scanning** | The app isn't looking for the device. Select **Scan**. |
| **Connecting** | The app is trying to connect for the first time. |
| **Connected** | It is connected right now. |
| **Waiting...** | It is waiting for the next reading. If it is green, everything is fine. |
| **Reconnecting** | The connection was lost and the app is trying to get it back. |

!!! note "Why does my Dexcom keep disconnecting?"
    It's completely normal. To save battery, a Dexcom sensor only connects for a few seconds every 5 minutes. The rest of the time you will see **Waiting...**. The Libre sensors normally stay connected.

If you want to know how good your connection is, look at [Read Success](../use/devices.md#percentage-of-readings-received).

## Keep a good connection

- Keep the iPhone within a few metres. Walls and your own body will reduce the distance.
- When you sleep, put the iPhone on the same side as the sensor if you can.
- Bluetooth does not go through water, so you will not receive readings whilst you are swimming.
- **Do not** force-close xDrip4iOS.

Most sensors keep the readings that were missed and send them when you are close again, so the gap in the chart is normally filled.

## Remove or replace a device

Select the device in the **Devices** tab and use the delete button. This only removes it from xDrip4iOS. It does **not** stop the sensor.

!!! warning
    Please don't delete your sensor just because there is a short gap in the readings. It nearly always comes back by itself. Follow [No readings or disconnections](../troubleshoot/connectionProblems.md) first.

When you change to a new sensor, read the page for your type of sensor. With a Dexcom G6 you keep the same transmitter for several sensors. With the others, you add the new sensor each time.
