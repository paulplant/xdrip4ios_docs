# Sensor

The **Sensor** screen shows the active sensor, available actions, and calibration information.

Select the sensor button in the toolbar at the top of **Home**.

When no transmitter is connected, the panel explains that a CGM transmitter is needed before sensor details and actions can appear.

![Sensor panel when no CGM transmitter is connected](../img/screenshots/ios/sensor-no-transmitter.png)

This is the empty state. After connecting a supported transmitter, the same panel can show sensor details, available actions, and calibration information.

## Sensor summary

The summary can show the sensor family, start date, elapsed time, remaining time, expected lifetime, transmitter information, and expiry state. The exact fields depend on the configured device.

Dexcom G7-family sensors and the CGM used by the Medtrum Nano Pump do not show manual start or stop controls in xDrip4iOS. The available controls for Libre and Dexcom G6/ONE depend on the connected transmitter.

When xDrip4iOS knows the expected expiry, optional **Sensor Ending Soon** and **Expected Sensor Expiry** reminders are available under **Settings > Alerts and Notifications > Alarms**. See [Alerts and Notifications](alertsAndNotifications.md#sensor-expiry-reminders).

## Start a sensor

If **Start Sensor** is available:

1. Confirm that the physical sensor is inserted and the transmitter is ready.
2. Select **Start Sensor**.
3. Enter the actual start time when requested.
4. Enter or scan the printed sensor code when the transmitter requests one.
5. Confirm the start.

Use only the code printed for the sensor. The transmitter can reject a wrong code or use it to calculate incorrect readings.

For a Dexcom G6 session, select **Use Without Code** when no sensor code is available. Check that **No code (0000)** is selected, then select **Continue**. If the transmitter has no active session, this starts a no-code session that requires calibrations after warm-up and periodically afterwards. xDrip4iOS shows a warning before this is confirmed.

If a Dexcom G6 sensor session is already running when the transmitter is added, select **Use Without Code**, then select **Continue** and confirm the warning. xDrip4iOS reads the existing session from the transmitter and does not start it again. See [Dexcom G6 and ONE](../connect/dexcomG5G6One.md#connecting-to-a-sensor-session-that-is-already-running).

From 7.3.0, **Transmitter Expired** means xDrip4iOS has blocked a new session because the native G6-family transmitter has reached its expected end. Use a replacement transmitter. For Anubis, the alert suggests restarting the transmitter. See [Anubis G6 transmitters](../connect/dexcomG5G6One.md#anubis-g6-transmitters).

### Scan a Dexcom G6 sensor label

When starting a new Dexcom G6 sensor, the sensor code screen provides four choices:

- Select **Scan with Camera** and place the Data Matrix on the sensor label inside the frame.
- Select **Choose Photo** and choose a clear photo containing one sensor label.
- Select **Manually Enter Code** and enter the four-digit code.
- Select **Use Without Code** when no code is available or the session is already running.

A successful scan fills in the sensor code and shows the lot number and sensor serial number from the label. Check this information before selecting **Continue**. You can still enter the code manually if the label cannot be read.

Scanning the label is optional. It is not needed when connecting to a G6 sensor session that is already running. Select **Use Without Code** for that process.

### Stored Dexcom G6 sensor information

When this information is available, **Sensor** can show:

- **Scanned Label Code** when the sensor label was scanned
- **Sensor Code** when the code was entered manually
- **Lot Number** and **Sensor Serial Number** when they were read from a scanned label.

A confirmed no-code session shows `0000 (No-code session)`. xDrip4iOS uses validated data from the transmitter to keep the displayed sensor information matched to the active session.

### Scan a Dexcom G7 applicator

When adding a G7-family sensor in **Primary Mode**, select **Scan with Camera** or **Choose Photo**, or select **Manually Enter Code** and enter the four-digit pairing code.

Scan the Data Matrix on the current applicator. A successful scan can show the sensor code, sensor serial number, manufacture date, and expiry date. Check the information before selecting **Continue**.

The applicator scan is part of Primary Mode setup. It does not start a second session when the sensor is already running. Keep the current applicator until xDrip4iOS has connected successfully.

The code screen is not shown in **Coexistence Mode** because the other app controls the sensor connection.

## Stop a sensor

Select **Stop Sensor** only when you intend to end the current sensor. Stopping a sensor is different from disconnecting or deleting its Bluetooth device.

For Dexcom G7, ONE+, Stelo, and Medtrum Nano Pump, xDrip4iOS follows the session information it receives. In Dexcom Coexistence Mode and for Medtrum, start and stop the sensor in the app that controls the system.

## When calibration is available

The calibration control appears only when the connected CGM accepts a user calibration. xDrip4iOS checks that the entered meter value is within the accepted glucose range before saving. For sensors using single-point calibration, the app requests the initial meter reading when calibration is needed.

To calibrate:

1. Wash and dry your hands.
2. Use an approved blood glucose meter.
3. Wait until glucose is stable.
4. Open **Sensor** and select **Calibrate**.
5. Enter the meter value in the unit shown by the app.
6. Review any large-difference warning before confirming.

After a valid meter value is entered, the calibration screen checks that value together with the recent trend and sensor noise. Before a valid value is entered, **Calibration Value** shows **Pending...**. The result indicates whether conditions are good, less suitable, or unsuitable for calibration.

This is guidance only. Follow the calibration instructions for the sensor and wait when glucose is changing quickly. A separate warning appears if the entered meter value differs greatly from the current sensor reading.

Open **Calibration Details** to see previous calibrations and their blood glucose value, raw sensor value, slope, and intercept.

When a Dexcom G6 transmitter requests two initial calibrations, the previous calibration value can be filled in for the second entry. Check it against the current meter reading before confirming it.

For a G7-family sensor, the screen can show whether a calibration is queued, sent, processing, completed, or rejected. Wait for the current calibration to finish before entering another one. If **Calibration not permitted** appears, the sensor is not accepting a calibration at that time.

After a Dexcom warm-up finishes, Home and the Live Activity can show **Waiting for first reading…** until the transmitter sends the first glucose value. This is normally a short transition and does not mean that the sensor has restarted its warm-up.

!!! warning
    Do not calibrate from another CGM value. Do not calibrate during rapid change unless the sensor manufacturer's procedure explicitly requires it. A poor calibration can affect later readings.

## Algorithm and Calibration Type

Some devices show **Algorithm Type** and **Calibration Type** after you select the device in **Devices**.

- **Native Algorithm** uses the value calculated for the sensor or transmitter.
- **xDrip Algorithm** calculates readings in xDrip4iOS and requires calibration.
- **Standard** uses the normal xDrip calibration method.
- **Multi-point** uses several previous calibrations and is intended for experienced users.

The available choices depend on the connected transmitter. A **Calibrate** button does not mean that calibration is required.

## Sensor Noise

Use **Sensor Noise** to see how smoothly readings from an active direct sensor have changed. It can help you spot periods of unusually variable readings, but it does not measure glucose accuracy.

1. Open **Sensor** on Home. When enough readings are available, the **Sensor Noise** section shows the last 30 minutes, 4 hours, and 12 hours.
2. Select **Sensor Noise** to open **Noise History**.
3. Choose an available range, such as 1, 3, or 7 days, or the complete sensor session. The available ranges depend on sensor age.

![Noise History with current 30-minute, 4-hour, and 12-hour measurements and a 7-day chart](../img/screenshots/ios/noise-history-populated.jpg)

*This Dexcom G6 example shows **Elevated** overall noise. The short-term values differ because each one summarizes a different time window. Your readings and status will vary.*

The status can be **Collecting data**, **Low**, **Elevated**, **Very High**, or **Extreme**. History opens at the widest useful range. Lower noise means readings changed more smoothly. **Collecting data** means there is not yet enough information for a status.

**Sensor Sensitivity** changes how early the app classifies the signal as noisy:

- **Sensitive** warns earlier.
- **Normal** uses the standard limits.
- **Permissive** allows more variation before warning.

Changing sensitivity changes when the app classifies readings as noisy. It does not change stored glucose or noise values. If a reading is doubtful or does not match symptoms, check it with an approved blood glucose meter.

## Sensor health warnings

xDrip4iOS can show a warning on **Home** when it detects:

- very high sensor noise over a prolonged period
- readings that remain unchanged for 30 minutes
- a temporary sensor issue reported by a supported transmitter
- a sensor failure
- a transmitter failure.

Select the warning to open the relevant Sensor or device screen. The warning can be dismissed after it has been reviewed.

![Home showing a Very High Sensor Noise warning](../img/screenshots/ios/sensor-health-warning-noise-test.png)

*This simulator screenshot uses the built-in test menu to show the warning layout. It has no connected sensor and shows no live noise measurements. In normal use, the warning appears when real sensor data meets the noise warning conditions.*

Optional iOS notifications for prolonged noise, an unchanged signal, and temporary sensor issues are controlled by **Sensor Health Warnings** under **Settings > Alerts and Notifications**. Sensor and transmitter failures use the **Sensor/Transmitter Failure** alarm configured with the other alarms.

These warnings do not confirm that a glucose value is accurate or inaccurate. Check a doubtful reading with an approved blood glucose meter and follow the instructions for the sensor.

## Sensor lifetime on Home

The sensor line near the bottom of **Home** can show elapsed time or estimated time remaining. Open **Settings > General > Home Screen > Sensor Lifetime** and select **Elapsed** or **Remaining**. The same choice is used by the Apple Watch app. This option changes the display only. It does not extend or stop the sensor.
