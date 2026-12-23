# Dexcom G6 and ONE

In this page, we will go through how to connect a Dexcom G6 or a Dexcom ONE to xDrip4iOS. It is also valid for the Anubis transmitters.

If you have a **G7** or a **ONE+**, go to [Dexcom G7, ONE+ and Stelo](dexcomG7OnePlusStelo.md) instead. The names are similar, but the ONE and the ONE+ are completely different sensors.

## How does it work?

These systems have two parts:

- The **sensor**, which you change every 10 days.
- The **transmitter**, which is the grey part that you clip into the sensor. It has its own battery and it lasts for about 3 months.

xDrip4iOS connects to the **transmitter**. This means that you only have to add it once, and you can then use it for several sensors.

You will receive a new reading every 5 minutes.

!!! info "Dexcom G5 support"
    The Dexcom G5 still works, but it is now very old. Select `Dexcom G6/ONE` if you still have one.

## What you need

- The **transmitter ID**. It has six characters, for example *80H9W4*. You will find it on the box of the transmitter, on the back of the transmitter itself or in the Dexcom app.
- The transmitter, clipped into a sensor that is on your body.
- **Master** selected in **Settings > Data Source**.
- Bluetooth switched on and allowed for xDrip4iOS.

The transmitter ID is **not** the four-digit sensor code. The sensor code is on the sticker of each sensor.

## Choose the connection mode

This is the most important decision, so let's take a moment. Ask yourself: **do I want to keep using the Dexcom app or CamAPS with this transmitter?**

- If **not**, choose **Primary Mode**. xDrip4iOS will control the transmitter.
- If **yes**, choose **Coexistence Mode**. The other app controls the transmitter and xDrip4iOS listens to the same readings.

![Connection mode choices for Dexcom G6/ONE](../img/screenshots/ios/dexcom-g6-connection-mode.png)

| | Primary Mode | Coexistence Mode |
| --- | --- | --- |
| Who controls the transmitter | xDrip4iOS | The Dexcom app or CamAPS |
| The other app must be... | **closed**, or without Bluetooth permission | **running** and receiving readings |
| You start and stop the sensor in... | xDrip4iOS | The other app |
| Dexcom Clarity gets your data | No | Yes, from the Dexcom app |
| If the other app stops | Nothing happens | **xDrip4iOS also stops** |

You can change the mode later in the device screen.

## Connect

If you chose **Primary Mode**, first stop the Dexcom app from "stealing" the connection. In your iPhone Settings, find the Dexcom app and disable its Bluetooth permission. This is not optional!

If you chose **Coexistence Mode**, first check that the other app is connected to the same transmitter and that it has a recent reading.

Then:

1. In xDrip4iOS, open **Devices > + > CGM** and select **Dexcom G6/ONE**.
2. Select the mode and then **OK**.
3. Enter the transmitter ID.
4. On the device screen, select **Scan**.
5. If iOS asks you to pair with the transmitter, accept it straight away. You only have about one minute.
6. Leave the iPhone next to you for up to 10 minutes. The transmitter only connects once every 5 minutes, so it can take a couple of attempts.
7. Check that there is a new reading on **Home**.

That's it.

## Understanding the connection status

The transmitter connects for a few seconds, sends the reading and disconnects again. It does this every 5 minutes to save its battery.

This means that you will nearly always see a green **Waiting...**. This is normal and it doesn't mean that there is a problem. **Please don't delete the transmitter because of this.**

**Connecting** means that it has never connected since you added it. If it stays like this for more than 15 minutes, check the transmitter ID.

## Sensor sessions

A *session* is the time from when you start a sensor until you stop it.

### Start a new sensor in Primary Mode

1. Put on the new sensor and clip in the transmitter.
2. Open [Sensor](../use/sensor.md) from the top of **Home** and start the sensor.
3. Enter the four-digit code of the **sensor**. You can also [scan the label](../use/sensor.md#scan-a-dexcom-g6-sensor-label).
4. Wait for the warm-up. It takes **2 hours** and there will be no readings. An Anubis takes about 50 minutes.

!!! tip
    Take a photo of the code before you throw away the sticker. With the code, you don't have to calibrate.

If you don't have the code, you can start the sensor without it. xDrip4iOS will use `0000`. In this case, the transmitter will ask you to **calibrate** with your blood glucose meter after the warm-up, and again from time to time.

In **Coexistence Mode**, always start and stop the sensor in the other app.

### Connecting to a sensor session that is already running

If the sensor was started in another app, you don't need to start it again.

If xDrip4iOS asks you for a sensor code:

1. Select **Use Without Code**.
2. Check that **No code (0000)** is selected.
3. Select **Continue** and confirm.

Don't worry, this will **not** restart your sensor. xDrip4iOS asks the transmitter for the session that is already running and uses its real start time. If the sensor was started with a code, it still has it.

Be careful if the transmitter doesn't have a session running. In this case, a new session without a code can be started and you will have to calibrate.

### If the transmitter has expired

A normal transmitter lasts for about 100 days. After that, it will not let you start a new sensor and xDrip4iOS will tell you. Check **Transmitter Expires** in the device screen before you put on a new sensor.

## Using the Dexcom G6 with xDrip4iOS and other apps

The transmitter has several "doors" for different devices, which are called Bluetooth *slots* or channels. Only one device can use each slot. If two apps try to use the same one, they will take the connection from each other and you will see gaps in both.

| What you want to do | What to select |
| --- | --- |
| Only use xDrip4iOS | **Primary Mode** and `Slot 2: Mobile App (Default)` |
| Use xDrip4iOS and the Dexcom app on the same iPhone | **Coexistence Mode** |
| Use xDrip4iOS and CamAPS | **Coexistence Mode**. See [Using xDrip4iOS with CamAPS](camAPS.md). |
| Use xDrip4iOS and a Dexcom receiver or a pump | **Primary Mode** and `Slot 2: Mobile App (Default)` |
| Receive the readings directly on your Apple Watch | See [Direct to Watch](../display/directToWatch.md) |

### Bluetooth Channel

**Most people never need to change this.**

If you have a reason to do it, open the transmitter in **Devices** and find **Bluetooth Channel** under **Developer Settings**. You can only change it in **Primary Mode**.

- `Slot 2: Mobile App (Default)` is the normal one for a phone.
- `Slot 1: Receiver or Pump` leaves the phone slot free for another app. **Do not** use it if you have a Dexcom receiver or a pump that needs the readings, because you could block it.
- `Slot 3: Anubis Extra` only appears with an Anubis transmitter. It is experimental on the iPhone. If you use Direct to Watch, leave this slot for the Watch.

The change is used the next time that the transmitter connects. If your readings stop, go back to `Slot 2: Mobile App (Default)`.

## Battery information

Select the transmitter in **Devices** to see **Voltage A** and **Voltage B**. The most important one is **Voltage B**. Select it to see how it has changed in [Battery History](../use/devices.md#battery-history).

The colour of the battery symbol tells you if the value is good, so you don't need to remember any numbers. You can also have a [Transmitter Battery Low](../use/alertsAndNotifications.md) alarm.

It is normal for the battery of an old transmitter to go down slowly. If it is low and you start to see gaps in the readings, it is time to change it.

## Transmitter dates

**Transmitter Expires** has a coloured dot:

- **Green**: there are more than 10 days left.
- **Yellow**: there are 10 days or fewer. Have a new transmitter ready.
- **Red**: it has expired.

## Change to a new transmitter

1. Stop the sensor.
2. Delete the old transmitter from **Devices**. Your readings are kept.
3. Add the new one with its new transmitter ID.

## Anubis G6 transmitters

An **Anubis** is a Dexcom G6 transmitter that has been modified by the community to last for longer. It is **not** a Dexcom product.

Add it in the same way as any other G6. xDrip4iOS will recognise it and you will see **Anubis** with a green check mark in the device screen.

These are the differences:

| | Normal G6 | Anubis |
| --- | --- | --- |
| Warm-up | 2 hours | About 50 minutes |
| Life of the transmitter | 100 days | 180 days |
| **Maximum Sensor Days** | 10 days | You can set up to 60 days |
| **Reset Transmitter** | No | Yes |
| Extra Bluetooth slot | No | Yes, `Slot 3: Anubis Extra` |

!!! warning
    **Maximum Sensor Days** only changes the reminder that you see in the app. It does **not** make the sensor last longer or make it more accurate. Sensors are designed for 10 days. If you use one for longer, you do so at your own risk, so check it often with a blood glucose meter.

## If it doesn't work

- Is the transmitter ID correct? It is easy to confuse `0` with `O`, and `8` with `B`.
- In **Primary Mode**, is there another phone or app close by that is connected to the same transmitter? This includes an old iPhone in a drawer.
- In **Coexistence Mode**, does the other app have a recent reading? If **not**, fix that first.
- Have you waited for at least 15 minutes?

If there are still no readings, go to [No readings or disconnections](../troubleshoot/connectionProblems.md).
