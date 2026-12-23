# Devices

In the **Devices** tab, you can add and check everything that connects to your iPhone, such as your sensor.

![Devices tab before a Bluetooth device is added](../img/screenshots/ios/devices-empty.png)

If you are a **follower**, you don't need to add anything here. It's normal that the list is empty.

## Device categories

| Category | What it is for |
| --- | --- |
| **CGM** | Your sensor or transmitter. This is where your readings come from. See [Add a direct CGM device](../connect/cgm.md). |
| **Follower Heartbeat** | Helps to keep the app awake when you are a follower. See [Follower Heartbeat devices](../connect/followerHeartbeat.md). |
| **M5Stack** | A small screen that shows your glucose. See [M5Stack and M5StickC](../connect/devices.md). |
| **NovoPen** | Imports your insulin doses. See [NovoPen](../connect/novoPen.md). |
| **Glucose Meters** | Imports your blood glucose and ketones. See [CareSens Dual](../connect/careSensDual.md). |

## Add a device

1. Select the **+** button.
2. Choose the category and then your device.
3. Follow the instructions on the screen.

![Add Device categories in xDrip4iOS](../img/screenshots/ios/device-type-chooser.png)

You can only have **one** CGM connected at a time. If you want to add another one, disconnect the first one.

If you have a long list of old devices, select **Hide inactive devices**.

## Device information

Select a device to see its details. The ones that you see depend on the device, but these are the most useful:

- the connection and how long it has been waiting
- the battery
- the signal
- how many readings have arrived
- the start and end of the sensor.

You can also give it an **Alias**, which is just a name that is easier to remember.

If you can't change an option, the device is probably connected. Disconnect it first.

## Connection status and wait time

| Status | What it means | What to do |
| --- | --- | --- |
| **Not Scanning** | The app isn't looking for it | Select **Scan** or **Connect** |
| **Scanning** | The app is looking for it | Keep the iPhone close and wait |
| **Connecting** | It has been added, but it has never connected | Wait for up to 15 minutes |
| **Connected** | It is connected now | Nothing |
| **Waiting...** in green | It is waiting for the next reading | Nothing, this is normal for a Dexcom |
| **Reconnecting** | The connection was lost | Move closer to the device and wait |

The clock shows how long it has been like this. With a Dexcom, it should start again every 5 minutes.

We would like to thank Dana Lewis for the idea of this clock.

## Percentage of readings received

**Read Success** tells you how many of the expected readings have arrived in the last 24 hours. It is the best way to find out if you have a connection problem.

1. Select your CGM and then **Read Success**.
2. Look at the percentage and at the chart for each hour.

| What you see | What it could mean |
| --- | --- |
| Nearly 100% | Everything is perfect |
| A few hours are bad | Where was your iPhone at that time? Maybe you left it in another room. |
| The nights are bad | You could be sleeping on the sensor, or the iPhone is on the other side of your body |
| All of the hours are a little bad | Check the signal, the battery and if another app is connected to the sensor |

It tells you if the readings have **arrived**. It doesn't tell you if they are correct.

## Signal Strength

This shows how well your iPhone can hear the device. Use it to find the best place for your iPhone, for example next to the bed.

1. Select your device and then **Signal Strength**.
2. Move the iPhone and see how the value changes.

The value is in **dBm** and it is always negative. The closer it is to zero, the better.

| Value | Signal |
| --- | --- |
| -50 to -70 | Good |
| -70 to -85 | Normal |
| -85 to -100 | Weak. You could have gaps. |

These values are only a guide, because they are different for each device.

A Libre, for example, stays connected and you can see the signal live. A Dexcom only connects every 5 minutes, so you will only see the last value.

![Signal Strength for a Dexcom device, showing a recent reading of -72 dBm](../img/screenshots/ios/signal-strength-dexcom.jpg)

A good signal doesn't mean that the glucose is correct. It only means that the connection is good.

## Battery History

Here you can see how the battery of your device has changed over time.

1. Select your device.
2. For a Dexcom, select **Voltage B**. For the others, select the battery.
3. Choose the number of days.

![Battery History for an Anubis G6, with the 12-day range selected](../img/screenshots/ios/battery-history-populated.jpg)

If the line goes down slowly, this is normal. If it starts to go down quickly, have a new transmitter ready.

A gap in the line just means that there wasn't any value at that time. It doesn't mean that the battery was empty. If you have just added the device, wait for some hours to see the first values.

If the device is not active any more, you will see its history up to the last reading.

## Delete a device

Select the device and then the delete button. This does **not** stop your sensor and it does **not** delete your readings.

!!! warning
    Please don't delete your device because of a short gap. If you do, you will need the transmitter ID, the pairing code or the Receiver ID to add it again.
