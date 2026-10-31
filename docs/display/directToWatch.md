# Direct to Watch

Use Direct to Watch when you want a supported Dexcom transmitter to send glucose readings to Apple Watch while the paired iPhone is not nearby. Set it up and test it while both devices are available, before relying on it away from the iPhone.

This is different from the normal xDrip4iOS Watch app and complications. Those displays normally receive their data from the iPhone. Direct to Watch adds a separate Bluetooth connection between the CGM and Apple Watch.

## Supported transmitters

Direct to Watch is available for:

- Dexcom G6 transmitters with an ID beginning with `8`
- Anubis G6 transmitters
- the Dexcom G7 family, including G7, ONE+, and Stelo.

The iPhone must be in Master mode and use the Dexcom device as its direct data source in either Primary or Coexistence mode. An active sensor must already be running on the iPhone.

For the G7 family, xDrip4iOS must use **Primary Mode** and be set up with the current four-digit pairing code. For the G7 family, Direct to Watch is not available when the iPhone uses **Coexistence Mode**.

## Bluetooth slots

The iPhone and Apple Watch need different Bluetooth slots. A slot cannot be shared by two devices.

- **Slot 1 · Medical device** is normally used by a receiver, pump, or another medical device.
- **Slot 2 · Mobile app** is normally used by the iPhone app.
- **Slot 3 · Watch** is available on the G7 family and <u>is the recommended Watch slot</u>.
- **Slot 3 · Anubis extra** is available on compatible Anubis transmitters and <u>is the recommended Watch slot</u>.

Standard G6 transmitters have only the medical-device and mobile-app slots. If the iPhone uses the mobile-app slot, the Watch can connect only through the medical-device slot.

!!! warning
    Do not assign the Watch to a slot used by a pump, receiver, another phone app, or another smartwatch. Adding the Watch can interrupt that device's glucose connection. Confirm the slot is unused before continuing.

## Add the Watch connection

First check that the iPhone is in Master mode, its direct Dexcom device is providing readings, and the sensor is active. Choose a Watch Bluetooth slot that is not used by a pump, receiver, or another app.

1. On the iPhone, open **Devices** and select the active Dexcom device.
2. Select **Direct to Watch**.
3. Select an available Bluetooth slot.
4. Select **Add Watch connection** and confirm any slot warning.
5. Open xDrip4iOS on Apple Watch.
6. Scroll to **Direct to Watch** and accept the Bluetooth pairing request if it appears.

Allow up to five minutes for the first connection and pairing. On the Watch, confirm that Direct to Watch shows the selected slot and a connection status. Wait for a new reading, and check its time before testing away from the iPhone. Sensor start, stop, and calibration controls remain on the iPhone.

## Using Direct to Watch

The **Direct to Watch** screen on Apple Watch shows the CGM type, Bluetooth slot, connection status, and readings waiting to synchronise with the iPhone.

The Watch stores readings that it collects. When it can communicate with the iPhone again, it sends those readings back to xDrip4iOS. This does not mean the transmitter can retrieve readings it never sent to either device. The app handles readings collected by both devices without creating duplicate glucose history.

Select **Collected Readings** on the Watch to review its readings. Compare their times with the latest reading on the iPhone after the devices reconnect.

!!! tip
    Set up Direct to Watch and allow it to make its first connection before you need it. You can then use **Pause Collection** on the Watch or the iPhone device screen to temporarily deactivate the feature. Triple-tap a glucose view in the Watch app to pause or resume collection quickly.

    Resume collection when you are away from your iPhone and want the Watch to collect readings directly. Pausing avoids the additional Watch battery use when direct collection is not needed.

!!! note
    Watch collection can be less reliable while the iPhone is also collecting readings. This is due to the way the transmitter manages its Bluetooth connections. Once you move away from the iPhone, Watch collection will usually become more reliable.

    To test this without leaving the iPhone behind, open **Direct to Watch** on the iPhone, select **Testing and Logs**, and enable **Pause iPhone collection**. Wait for a new Watch reading and check its time. Disable the test switch when you finish so the iPhone resumes collecting.

## Watch alerts

On the Watch, choose which direct-collection alerts you want. Direct to Watch provides independent switches for:

- **Urgent Low**
- **Low**
- **Missed Readings**.

The glucose thresholds follow the active iPhone alarm schedules. Watch glucose alerts are used only while Watch collection is running and the Watch has not communicated with the iPhone for more than 60 seconds. The Missed Readings alert is shown when the Watch has not received a reading for more than 20 minutes. Test the alerts you need before relying on them.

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

If the status is connected but the latest reading is old, wait for the next expected transmitter reading and check its time again. Use **Reset connection** on Apple Watch only if the saved pairing must be cleared and created again. On the iPhone, **Testing and Logs** can request Watch logs and share the received log for support.
