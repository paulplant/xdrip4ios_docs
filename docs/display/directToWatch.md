# Direct to Watch

Direct to Watch lets Apple Watch collect glucose readings from a supported sensor over Bluetooth, even while the iPhone is away. Choose your sensor to see how to set it up and what to do before you leave.

- [**Dexcom Direct to Watch**](#dexcom-direct-to-watch). The iPhone and Watch can collect at the same time. Turn Watch collection on or off as needed.
- [**Libre Direct to Watch**](#libre-direct-to-watch). One device collects at a time. Switch collection to the Watch while the iPhone is still nearby.

<a id="how-readings-move"></a>
<a id="upload-watch-readings-to-nightscout"></a>
<a id="upload-watch-readings-to-cloud-services"></a>

The Watch can collect over Bluetooth without internet access. It can sync its readings to the iPhone when the devices can communicate. With internet access, it can also upload directly to a configured service. See [Dexcom cloud uploads](#dexcom-cloud-uploads) or [Libre cloud uploads](#libre-cloud-uploads).

## Dexcom Direct to Watch

Dexcom gives the Watch its own Bluetooth slot. The iPhone can keep collecting while the Watch collects. Set up and check the Watch connection while both devices are nearby.

### Before you start with Dexcom

Direct to Watch supports Dexcom G6 transmitters with an ID beginning with `8`, compatible Anubis G6 transmitters, and the Dexcom G7 family, including G7, ONE+, and Stelo.

Set the iPhone to **Master** mode and check that it is receiving current readings. For G6, xDrip4iOS must be using the transmitter's own glucose calculation. For G7, ONE+, or Stelo, use **Primary Mode** and the current four-digit pairing code. See the [G6 and Anubis setup guide](../connect/dexcomG5G6One.md) or the [G7, ONE+, and Stelo setup guide](../connect/dexcomG7OnePlusStelo.md).

<a id="bluetooth-slots"></a>

### Dexcom Bluetooth slots

Choose a free Bluetooth slot for the Watch. Each slot can be used by one device at a time.

- **Slot 1 · Medical device** is usually used by a receiver or pump.
- **Slot 2 · Mobile app** is usually used by the iPhone app.
- **Slot 3 · Watch** is recommended for the G7 family.
- **Slot 3 · Anubis extra** is recommended for compatible Anubis transmitters.

Standard G6 has two slots. If the iPhone uses the mobile app slot, the Watch can use the medical device slot only if it is free.

!!! warning
    Check that the selected slot is free before adding the Watch. Using a slot already assigned to a pump, receiver, phone app, or another smartwatch can interrupt that device's glucose connection.

### Add the Dexcom Watch connection

1. On the iPhone, open **Devices**, select the active Dexcom device, then open **Direct to Watch**.
2. Select a free slot and tap **Add Watch connection**.
3. Open xDrip4iOS on Apple Watch and swipe to **Direct to Watch**.
4. Accept the Bluetooth pairing request if it appears.
5. Allow up to five minutes for the first connection. Check that the Watch shows a new reading before relying on it away from the iPhone.

![Dexcom Direct to Watch setup showing the available Bluetooth slots](../img/screenshots/ios/direct-to-watch-no-connection.jpg)

*This Anubis example shows the iPhone using Slot 2 and Slot 3 selected for the Watch. **Add Watch connection** saves the selection and starts setup.*

Use the iPhone to start, stop, or calibrate the sensor where supported.

<a id="pause-collection-or-test-the-connection"></a>
<a id="collection-controls-and-testing"></a>

### Pause or resume Dexcom collection

Open **Direct to Watch** on the iPhone or Apple Watch and tap **Pause Collection** or **Resume Collection**. You can also tap a glucose view in the Watch app three times quickly. The iPhone keeps its own connection when you pause the Watch.

![Dexcom Watch screen showing Collecting and Pause Collection](../img/screenshots/watch/direct-to-watch-collecting-live.png)

### Check Dexcom readings and alerts

Open **Direct to Watch** on Apple Watch. **Connection details** shows the sensor connection, iPhone connection, and readings waiting to sync. Under **Diagnosis**, open **Collected Readings** to see reading times and gaps.

The Watch sends readings to the iPhone when it can reach it. It keeps unsynced readings until the iPhone saves them and can recover missing readings from the current Watch collection session when the sensor still has them.

In **Direct to Watch > Alerts**, turn on the alerts you want. **Urgent Low** and **Low** use the active iPhone alarm schedule. **Missed Readings** alerts after more than 20 minutes without a Watch reading. These alerts apply while the Watch is collecting and has been out of communication with the iPhone for more than 60 seconds.

### Dexcom cloud uploads

1. On the iPhone, configure [Nightscout](../services/nightscout.md), [Dexcom Share](../services/dexcomShare.md), or both. For Nightscout, turn on **Upload to Nightscout** under **Settings > Data Source**.
2. Open **Devices**, select the active Dexcom device, and go to **Direct to Watch > Upload Readings**.
3. Turn on **Allow cloud upload**. Check the status of each service shown.

The Watch needs Wi-Fi or cellular internet. It can upload new readings when the iPhone is unreachable or **Disable Watch Sync** is on. Any configured upload schedule still applies. Open **Collected Readings** on the Watch to check the upload status for each service. Confirm the latest reading and its time in the destination service.

### If the Dexcom Watch reading is old

- Check **Direct to Watch > Connection details** on the Watch. Confirm that Watch collection is active and that the Watch and iPhone use different Bluetooth slots.
- If the connection is new, allow up to five minutes for pairing. For G7, ONE+, or Stelo, check that the iPhone is using **Primary Mode** and has the current pairing code.
- If readings are intermittent while both devices are nearby, test the Watch on its own. On the iPhone, open **Direct to Watch > Testing and Logs**, turn on **Disable iPhone Collection**, and wait for a new Watch reading. Turn the switch off when you finish.
- To test cloud uploads while the iPhone is nearby, turn on **Disable Watch Sync** in **Testing and Logs** while the Watch collects a new reading. Check the destination and turn the switch off when you finish.
- If you need to pair the sensor again, use **Reset connection** on Apple Watch when available. For support, use **Testing and Logs** on the iPhone to request and share the Watch log.

After setup, check that new readings continue while the Watch app is out of view. watchOS controls background Bluetooth operation.

## Libre Direct to Watch

Libre gives one device the sensor connection at a time. **Switch to Watch** moves that connection from the iPhone to Apple Watch. Do this while both devices are nearby. Once the Watch has a fresh reading, you can leave the iPhone behind.

### Before you start with Libre

- Libre 2 EU and Libre 2 Plus EU sensors. (Gen 2 Libre 2 US/CA/AUS/LATAM sensors are not currently compatible.)
- Libre 3 and Libre 3 Plus sensors.

Connect the sensor to xDrip4iOS on the iPhone first. The iPhone must be in **Master** mode and receiving current readings. For Libre 2 EU and Libre 2 Plus EU, select **Native Algorithm** in the device settings before switching. Check the active sensor in **Devices** for **Direct to Watch**.

### Switch a Libre sensor between iPhone and Watch

**Before you leave**

1. On the iPhone, open **Devices**, select the active Libre sensor, then open **Direct to Watch**.
2. Open xDrip4iOS on Apple Watch and keep its screen awake.
3. On the iPhone, tap **Add Watch connection** the first time you set up the Watch. The iPhone keeps collecting until you switch.
4. Tap **Switch to Watch** while the two devices can communicate.
5. Wait for a new reading on the Watch and check its timestamp before leaving.

**When you return**

Keep both devices nearby and tap **Switch to iPhone**. Wait for a new reading on the iPhone. The sensor resumes sending readings directly to the iPhone.

Use the **Direct to Watch** screen on either device to switch collection. On the Watch, you can also tap a glucose view three times quickly. If you start the switch from the Watch, open xDrip4iOS on the iPhone so the devices can communicate.

The Watch uses the glucose adjustment applied on the iPhone. Switch collection back to the iPhone before changing the adjustment.

### Check Libre readings and alerts

While the Watch is collecting, open **Direct to Watch** on Apple Watch to check the sensor connection and readings waiting to sync. Under **Diagnosis**, open **Collected Readings** to see reading times and gaps.

The Watch can send its readings to the iPhone while it continues collecting from the sensor. It keeps unsynced readings until the iPhone saves them, including after you switch collection back to the iPhone. It can recover missing readings from the current Watch collection session when the sensor still has them.

In **Direct to Watch > Alerts**, turn on the alerts you want. **Urgent Low** and **Low** use the active iPhone alarm schedule. **Missed Readings** alerts after more than 20 minutes without a Watch reading. These alerts apply while the Watch is collecting and has been out of communication with the iPhone for more than 60 seconds.

### Libre cloud uploads

1. On the iPhone, configure [Nightscout](../services/nightscout.md), [Dexcom Share](../services/dexcomShare.md), or both. For Nightscout, turn on **Upload to Nightscout** under **Settings > Data Source**.
2. Open **Devices**, select the active Libre sensor, and go to **Direct to Watch > Upload Readings**.
3. Turn on **Allow cloud upload**. Switch collection to the Watch, then check the status of each service shown.

While collecting, the Watch can upload new readings over Wi-Fi or cellular when the iPhone is unreachable or **Disable Watch Sync** is on. Any configured upload schedule still applies. Open **Collected Readings** on the Watch to check the upload status for each service. Confirm the latest reading and its time in the destination service.

### If the Libre switch is incomplete

- Bring the devices together and open xDrip4iOS on both. Keep the Watch screen awake while switching.
- If **Switch to Watch** is unavailable, check that the iPhone has received a reading from the active sensor and that the Watch connection has been added.
- If the switch cannot be confirmed, open **Direct to Watch** on the iPhone and retry from there. Check the receiving device for a new reading to confirm the switch.
- For support, use **Testing and Logs** on the iPhone to request and share the Watch log.
- After switching to the Watch, check that new readings continue while the Watch app is out of view. watchOS controls background Bluetooth operation.
