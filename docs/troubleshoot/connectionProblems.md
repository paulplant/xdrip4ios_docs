# No readings or disconnections

Use this page if you connect **your own sensor** to xDrip4iOS and the readings are old or missing. If you follow another person, go to [Follower and service problems](follower.md).

!!! danger
    Whilst you don't have readings, use your blood glucose meter.

## Is it really a problem?

- A Dexcom sends a reading every **5 minutes** and it disconnects in between. A green **Waiting...** is normal.
- A new sensor doesn't have readings during its **warm-up**. This takes from 30 minutes to 2 hours.
- If you have been away from your iPhone, the missing readings normally appear by themselves after 5 to 10 minutes.

If there is no new reading after **15 minutes** with the iPhone next to you, continue here.

## Check these things in order

1. Is the sensor still on your body and has it **not ended**?
2. Is **Bluetooth** switched on?
3. Does xDrip4iOS have **permission** to use Bluetooth? Check it in your iPhone **Settings > Privacy & Security > Bluetooth**.
4. Is **Master** selected in **Settings > Data Source**?
5. Open **Devices** and select your sensor. What is its status? See the table below.
6. Is **another app or phone** using the same sensor? This is the most common reason. Read the section for your sensor.
7. Is the **battery** of the transmitter low?
8. **Restart the iPhone**, open xDrip4iOS and wait for 10 minutes.

![Devices tab with no Bluetooth device configured](../img/screenshots/ios/devices-empty.png)

If your list is empty like this, the sensor hasn't been added. See [Add a direct CGM device](../connect/cgm.md).

## Status meanings

| Status | What to do |
| --- | --- |
| **Not Scanning** | Select **Scan** or **Connect** |
| **Scanning** | The app can't find it. Move closer and check that the ID is correct. |
| **Connecting** | It has never connected. Wait for up to 15 minutes. |
| **Connected** | The Bluetooth is working. Wait for the next reading. |
| **Waiting...** | Normal for a Dexcom. If it has been waiting for more than 10 minutes, continue with this page. |
| **Reconnecting** | The connection was lost. Move closer. |
| **NFC scan needed** | Scan your Libre 2 again |
| Unauthorized | Give Bluetooth permission to xDrip4iOS |
| Powered off | Switch on Bluetooth |

## Check your sensor

### Dexcom G6 and ONE

- In **Coexistence Mode**, open the Dexcom app or CamAPS. Does it have a recent reading? If **not**, fix it there. If you swiped it away, open it again.
- In **Primary Mode**, check that the Dexcom app doesn't have Bluetooth permission.
- Is **Bluetooth Channel** set to `Slot 2: Mobile App (Default)`?
- Is the transmitter more than 3 months old? Check **Transmitter Expires** and the battery.

More information in [Dexcom G6 and ONE](../connect/dexcomG5G6One.md).

### Dexcom G7, ONE+, and Stelo

- In **Coexistence Mode**, open the other app and check that it has a recent reading.
- In **Primary Mode**, check that the Dexcom app isn't using the sensor.
- Have you put on a **new sensor**? You must add it again with its own pairing code.
- Are you using a different slot? Go back to `Slot 2: Mobile App (Default)`.

More information in [Dexcom G7, ONE+ and Stelo](../connect/dexcomG7OnePlusStelo.md).

<a id="libre-2-and-libre-2-plus-eu"></a>

### Libre 2 and Libre 2 Plus

- Is the Bluetooth permission of the **Libre app** still disabled? If you installed it again or updated it, check it once more. If it has stolen the connection, disable the permission and scan the sensor again in xDrip4iOS.
- Has another iPhone scanned the sensor?
- Does CamAPS use it? Then xDrip4iOS [can't connect](../connect/camAPS.md).

Don't scan it again and again. It doesn't help if the app hasn't asked for it.

More information in [Libre 2 and Libre 2 Plus](../connect/libre2.md).

### Libre 3 and Libre 3 Plus

- Is Bluetooth disabled for the Libre app, also on your old phone?
- Did you choose the correct way to connect? **Start a new sensor** is only for a new one.
- Is the Receiver ID from **this** sensor?
- If it says that the credentials are unavailable, connect to the internet and select **Retry download**.

More information in [Libre 3 / 3 Plus](../connect/libre3.md).

### Libre with MiaoMiao or Bubble

- Charge the transmitter. Even if the app shows some battery, try it.
- Take it off and put it back on, flat and in the correct position.
- If it is connected but there are no readings, it can't read the sensor.

More information in [Libre with MiaoMiao or Bubble](../connect/libreTransmitters.md).

### Medtrum Nano Pump

Open **EasyPatch**. If there isn't a recent reading there, fix it in the Medtrum system first. More information in [Medtrum Nano Pump](../connect/medtrum.md).

## I have gaps every day

Select your sensor in **Devices** and open [Read Success](../use/devices.md#percentage-of-readings-received). Look at which hours are bad and try to remember what you were doing.

- **At night:** you could be sleeping on top of the sensor. Put the iPhone on the same side.
- **At work or at school:** is the iPhone in a bag or in another room?
- **All day long:** open [Signal Strength](../use/devices.md#signal-strength) with the iPhone in its usual place. If the signal is good, look for another app that is using the sensor.

## Missing readings after a short gap

When the connection comes back, you will see the current reading first and then the missing ones. Give it 10 minutes.

These old readings don't start any alarms.

## If nothing works

Only do this after you have tried everything else. Write down the transmitter ID, the pairing code or the Receiver ID first.

1. Delete the device in **Devices**.
2. Restart the iPhone.
3. Add it again. Your sensor will **not** be restarted if you choose the option for a sensor that is already running:

| Sensor | What to select |
| --- | --- |
| Dexcom G6 and ONE | **Use Without Code** |
| Dexcom G7, ONE+ and Stelo | The same steps as for a new sensor |
| Libre 2 | **Connect a running sensor** |
| Libre 3 | **Connect using Receiver ID** or **Import from original app** |

If there is still no reading, the sensor itself could be broken. If its own app or reader can't read it either, contact the maker and ask for a new one.

Otherwise, read [How to ask for help](reportingIssues.md) and tell us your **Read Success** percentage.
