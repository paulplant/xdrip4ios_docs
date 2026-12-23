# Devices

The Devices tab manages CGM, Follower Heartbeat, and M5Stack devices.

## Device categories

- **CGM** devices provide direct glucose data in Master mode.
- **Follower Heartbeat** devices can help Follower mode check for readings in the background. They do not provide glucose.
- **M5Stack** devices receive glucose display data from xDrip4iOS.

The screen groups saved devices by category and shows their type, connection state, and ID or name.

![Devices tab before a Bluetooth device is added](../img/screenshots/ios/devices-empty.png)

*The empty list is normal before the first device is configured. Select the plus button to begin.*

## Add a device

Select the add button, select a category, and then select the device family. xDrip4iOS then shows the setup fields and actions for that device.

The **CGM** category lists the direct CGM families supported by xDrip4iOS. Before scanning for Libre 2, Dexcom, or Medtrum Nano Pump, the app shows the connection requirement for that system. Read and complete it before selecting **Scan**.

![Add Device categories in xDrip4iOS](../img/screenshots/ios/device-type-chooser.png)

*Choose CGM for a direct glucose sensor. The CGM list is separate from M5Stack and Follower Heartbeat devices.*

**Add CGM** groups compatible choices by device family and shows more detail in each row. The add menu also offers [NovoPen](../connect/novoPen.md) and [Glucose Meters](../connect/careSensDual.md) on supported devices. Use **Hide inactive devices** to filter the device list.

## Device information

Select a device in the **Devices** tab. The controls depend on the device. A CGM page can include:

- name or alias
- transmitter ID
- battery information
- sensor details
- Dexcom connection mode and Bluetooth channel
- Direct to Watch settings for supported Dexcom devices and compatible Libre sensors
- Bluetooth signal strength
- the percentage of expected readings received
- Libre calibration options
- a delete control.

An unavailable control can indicate that the device is connected, that another CGM is active, that an NFC scan is required, or that the selected family does not support the function.

Compatible heartbeat and display devices can show a battery level. The row is hidden when the device does not provide a supported value.

## Signal Strength

Use **Signal Strength** when a device disconnects or readings arrive late. It shows the Bluetooth signal received by the iPhone, not the accuracy of the glucose reading.

1. Open **Devices** and select the device.
2. Select **Signal Strength**.
3. Move the iPhone or device, then compare the value. A less negative dBm value indicates a stronger signal.

Devices that stay connected show a live chart for the last two minutes. It updates about once per second while this screen is open and the device is connected. Dexcom devices connect only briefly for each reading, so their screen shows the most recent measurement and its age instead of a continuous chart.

![Signal Strength for a DexcomSC device, showing a recent reading of -72 dBm](../img/screenshots/ios/signal-strength-dexcom.jpg)

*This DexcomSC example shows a single recent measurement and how long ago it arrived. Other continuously connected devices can show a live chart instead.*

Try changing distance, body position, or a case to see whether reception improves. An old measurement is not a live signal. Signal strength can help explain a connection problem, but a strong signal does not prove that a glucose value is accurate.

## Battery History

Use **Battery History** to see how a supported device's reported battery value has changed. It is a record of values received from the device, not a prediction of remaining life.

1. Open **Devices** and select the device.
2. For Dexcom G6 and G7-family devices, select **Voltage B**. For a compatible heartbeat, MiaoMiao, Bubble, or M5Stack device, select its battery value when the row shows an arrow.
3. Choose an available time range to inspect the trend. The range can include 3, 7, or 12 days and the recorded device lifetime.

![Battery History for an Anubis G6, with the 12-day range selected](../img/screenshots/ios/battery-history-populated.jpg)

*This example shows the reported voltage history for one Anubis G6. The selected range and voltage are device-specific. They are not a remaining-life estimate.*

The chart shows values received from the device. A gap means that no battery value was recorded during that period. It does not prove that the device was off or its battery was empty.

For a newly added device, **No battery history** can remain until the next battery reading arrives. The battery symbol shows the current status. Use the chart to review changes over time.

When a saved device is inactive, the chart ends at its last genuine reading. The inactive status and red date labels distinguish stored history from a live value. Do not interpret the last value as the current battery level.

## Connection status and wait time

The device list and device information page distinguish these states:

- **Not Scanning** means that the device is not active.
- **Scanning** means that xDrip4iOS is searching for a new device.
- **Connecting** means that the device is active but has not yet completed its first connection.
- **Connected** means that Bluetooth is connected at that moment.
- **Waiting...** is the normal green state for a Dexcom device between readings after it has connected successfully.
- **Reconnecting** means that a continuously connected device has unexpectedly disconnected and xDrip4iOS is trying to restore it.

**Scanning**, **Connecting**, **Waiting...**, and **Reconnecting** show a clock and the elapsed time. For a Dexcom device, the **Waiting...** timer normally restarts after each brief connection. Check the glucose reading time if the wait becomes longer than the normal reading interval.

The connection timer was proposed by Dana Lewis and adapted for xDrip4iOS.

## Percentage of readings received

Use **Read Success** to find when a compatible CGM missed expected readings during the last 24 hours.

1. Open **Devices** and select the CGM.
2. Select **Read Success**.
3. Compare the received and expected counts, then look at the hourly chart to see whether gaps are occasional or repeated.

The expected count uses the normal reading interval observed for that transmitter. A low percentage identifies missing readings, but it does not explain their cause or assess the accuracy of readings that did arrive. Check the device's connection status and [Signal Strength](#signal-strength) when investigating a connection problem.

## Delete a device

Deleting removes the device from xDrip4iOS. It does not stop the physical sensor or delete data from an online service.
