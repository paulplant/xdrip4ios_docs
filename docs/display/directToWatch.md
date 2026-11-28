# Direct to Watch

Use Direct to Watch when you want a supported Dexcom transmitter to send glucose readings to Apple Watch while the paired iPhone is not nearby. Set it up and test it while both devices are available, before relying on it away from the iPhone.

This is different from the normal xDrip4iOS Watch app and complications. Those displays normally receive their data from the iPhone. Direct to Watch adds a separate Bluetooth connection between the CGM and Apple Watch.

## How readings move

A Watch connection can collect readings even when the iPhone is not nearby. It uses three separate paths:

- **Collection · CGM to Watch:** The Watch receives readings directly from the transmitter and stores them.
- **Sync · Watch to iPhone:** When the devices can communicate, the Watch sends collected readings back to xDrip4iOS.
- **Optional upload · Watch to Nightscout or Dexcom Share:** From 7.3.0, the Watch can send collected readings directly to either configured service when it has internet access.

The Watch can collect without internet and send its readings to the iPhone later.

## Supported transmitters

Direct to Watch is available for:

- Dexcom G6 transmitters with an ID beginning with `8`
- Anubis G6 transmitters
- the Dexcom G7 family, including G7, ONE+, and Stelo.

See the [Dexcom G6 and Anubis setup guide](../connect/dexcomG5G6One.md) or the [Dexcom G7, ONE+, and Stelo setup guide](../connect/dexcomG7OnePlusStelo.md) before adding the Watch connection.

The iPhone must be in **Master** mode with the supported Dexcom device active and a sensor already running. G6 requires native calculated glucose on the iPhone. G7-family devices require **Primary Mode** and the current four-digit pairing code.

![The Devices tab before a Bluetooth CGM has been added](../img/screenshots/ios/devices-empty.png)

*This is the empty Devices screen. Add a [supported Dexcom device](../connect/cgm.md) and start its sensor first. The Direct to Watch option appears on the active device screen after these requirements are met.*

!!! tip "If Direct to Watch is missing"
    Confirm that the iPhone is receiving readings from a supported Dexcom device and that its sensor is active. For G7, ONE+, or Stelo, the iPhone must use **Primary Mode**. The option is not shown for an unconfigured or inactive device.

## Bluetooth slots

The iPhone and Apple Watch need different Bluetooth slots. A slot cannot be shared by two devices.

- **Slot 1 · Medical device** is normally used by a receiver, pump, or another medical device.
- **Slot 2 · Mobile app** is normally used by the iPhone app.
- **Slot 3 · Watch** is available on the G7 family and <u>is the recommended Watch slot</u>.
- **Slot 3 · Anubis extra** is available on compatible Anubis transmitters and <u>is the recommended Watch slot</u>.

Standard G6 transmitters have only the medical-device and mobile-app slots. If the iPhone uses the mobile-app slot, the Watch can connect only through the medical-device slot.

On Anubis, the G6 **Bluetooth Channel** setting labels Slot 3 experimental for an iPhone connection. Direct to Watch assigns a slot to the Watch separately. You can use Slot 3 for Watch collection while keeping the iPhone on a different slot.

!!! warning
    Do not assign the Watch to a slot used by a pump, receiver, another phone app, or another smartwatch. Adding the Watch can interrupt that device's glucose connection. Confirm the slot is unused before continuing.

## Add the Watch connection

First check that the iPhone is in Master mode, its direct Dexcom device is providing readings, and the sensor is active. Choose a Watch Bluetooth slot that is not used by a pump, receiver, or another app.

![iPhone Direct to Watch screen with no connection added and Bluetooth slot choices](../img/screenshots/ios/direct-to-watch-no-connection.jpg)

*This example has no Watch connection yet. Slot 2 is used by the iPhone, so Slot 3 · Anubis extra is recommended. Your available slots depend on your transmitter. The green check marks the selected slot, not a connected Watch.*

1. On the iPhone, open **Devices** and select the active Dexcom device.
2. Select **Direct to Watch**.
3. Select an available Bluetooth slot.
4. Select **Add Watch connection** and confirm any slot warning.
5. Open xDrip4iOS on Apple Watch.
6. Swipe to **Direct to Watch** and accept the Bluetooth pairing request if it appears.

Allow up to five minutes for the first connection and pairing. On the Watch, confirm that Direct to Watch shows the selected slot and a connection status. Wait for a new reading, and check its time before testing away from the iPhone. Sensor start, stop, and calibration controls remain on the iPhone.

!!! warning
    If you see **No Connection Added**, the Watch has not been set up yet. Selecting a slot alone does not add the connection. Continue with **Add Watch connection** and complete pairing on the Watch.

## Using Direct to Watch

Open xDrip4iOS on Apple Watch and swipe left through its chart views to **Direct to Watch**. This page shows the CGM type, Bluetooth slot, collection status, iPhone connection, and readings waiting to sync.

![Apple Watch Direct to Watch page with Collecting status and the Pause Collection control](../img/screenshots/watch/direct-to-watch-collecting-live.png)

*The green **Collecting** card shows that the Watch is receiving readings. Select **Pause Collection** to stop direct collection, or use the same control to resume it later.*

Scroll down to **Connection details** to check CGM collection, iPhone communication, and sync. When cloud upload is enabled, this section also shows the state of each upload service. **Enabled** indicates readiness to upload. To confirm delivery, check the reading in the destination service.

The Watch stores readings that it collects and sends them to the iPhone when the devices can communicate again. The app handles readings collected by both devices without creating duplicate glucose history.

Scroll farther down to find **Alerts** and, under **Diagnosis**, **Collected Readings**.

![Apple Watch Direct to Watch screen showing the Alerts and Collected Readings options](../img/screenshots/watch/direct-to-watch-options-live.png)

Open **Collected Readings** to review timestamps, glucose values, and intervals between readings. The list includes both synced readings and readings waiting for sync. Rows are newest first. Yellow markers show when collection paused or resumed.

<a id="upload-watch-readings-to-nightscout"></a>

## Upload Watch readings to cloud services

**Allow cloud upload** is available from 7.3.0. Set up the iPhone and Apple Watch apps from the same build.

1. Configure and test [Nightscout](../services/nightscout.md), [Dexcom Share](../services/dexcomShare.md), or both on the iPhone. For Nightscout, also enable **Upload to Nightscout** under **Settings > Data Source**.
2. In **Devices**, select the active Dexcom device and open **Direct to Watch**.
3. With the Watch connection added, enable **Allow cloud upload** under **Upload Readings**.
4. Check the separate **Nightscout** and **Dexcom Share Upload** rows. If a service is disabled, check its setup on the iPhone. If it is paused, check whether Watch collection is paused.

The Watch needs Wi-Fi or cellular internet. It can upload a new reading that it collects when the iPhone is unreachable or **Disable Watch Sync** is on. Uploads also follow any schedule configured for the service. Nightscout and Dexcom Share are tracked independently.

On Apple Watch, open **Direct to Watch > Collected Readings** to check upload status for individual readings. When cloud upload is on, the first cloud icon is for Nightscout and the second is for Dexcom Share. Green means **Uploaded**, orange means **Pending**, red means **Error**, and grey means **Disabled** or **Not tracked**. Check each destination for the reading and its timestamp.

## Pause collection or test the connection

Use **Pause Collection** or **Resume Collection** on the Watch or in **Direct to Watch** on the iPhone. You can also triple-tap a glucose view in the Watch app. Pausing can reduce Watch battery use when direct collection is unnecessary.

Watch collection can be less reliable while the iPhone is also collecting. To test while the devices are together, open **Direct to Watch > Testing and Logs** on the iPhone. Turn on **Disable iPhone Collection**, then wait for a new Watch reading. To test Watch upload with the iPhone nearby, turn on **Disable Watch Sync** and check the destination after the Watch collects a reading.

![iPhone Testing and Logs screen with both test switches off](../img/screenshots/ios/direct-to-watch-testing-logs.jpg)

Turn off both testing switches when you finish so the iPhone can collect and sync normally. From 7.3.0, pausing Watch collection also clears both testing switches.

## Watch alerts

On the Watch, open **Direct to Watch**, then select **Alerts**. Choose which direct-collection alerts you want:

- **Urgent Low**
- **Low**
- **Missed Readings**.

![Apple Watch Direct to Watch Alerts screen with Urgent Low, Low, and Missed Readings currently turned off](../img/screenshots/watch/direct-to-watch-alerts-live.png)

*This real capture shows all three switches turned off. The **60 mg/dL** and **65 mg/dL** thresholds reflect one user's iPhone alarm schedule. They are examples, not recommended settings. Your Watch shows the thresholds from your active schedule.*

The threshold shown under **Urgent Low** and **Low** comes from the active iPhone alarm schedule. If the Watch says the schedule is unavailable, check that schedule on the iPhone. **Missed Readings** is a separate switch. It alerts when the Watch has not received a reading for more than 20 minutes.

Watch glucose alerts are used only while Watch collection is running and the Watch has not communicated with the iPhone for more than 60 seconds. Test the alerts you need before relying on them.

These settings do not replace the normal iPhone alarms. Check both devices after changing an alarm schedule.

## Background collection

watchOS controls Bluetooth background operation. Test Direct to Watch on your own Watch before relying on it while away from the iPhone. Compare the reading time and confirm that new readings continue while the Watch app is not visible.

Direct to Watch does not guarantee continuous readings or alarms. Keep the safety methods recommended for your CGM system.

## If the Watch does not receive readings

Open **Direct to Watch** on Apple Watch and check its status. Confirm that:

- the iPhone still has the correct active sensor
- the iPhone and Watch use different Bluetooth slots
- the G7 family is in Primary Mode and has the current pairing code
- the xDrip4iOS Watch app is installed
- Watch collection is not paused.

Check **Connection details** to see which part of the connection is waiting. The iPhone can be connected while the CGM is still waiting for a reading.

![Watch connection details showing the iPhone connected while the CGM is still waiting](../img/screenshots/watch/direct-to-watch-connection-details.jpg)

*In this real example the iPhone is connected, but the CGM status is Waiting. A connected iPhone alone does not mean the Watch has received a new sensor reading.*

If the status is connected but the latest reading is old, wait for the next expected transmitter reading and check its time again. Use **Reset connection** on Apple Watch only if the saved pairing must be cleared and created again. On the iPhone, **Testing and Logs** can request Watch logs and share the received log for support.
