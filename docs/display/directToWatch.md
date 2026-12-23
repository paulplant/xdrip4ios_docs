# Direct to Watch

With **Direct to Watch**, your Apple Watch receives the readings straight from the sensor. This means that you can go for a run or to the beach and leave your iPhone at home.

## Can I use it?

| Your sensor | Does it work? | How does it work? |
| --- | --- | --- |
| Dexcom G7, ONE+ and Stelo, in **Primary Mode** | **Yes** | The iPhone and the Watch are connected at the same time |
| Dexcom G6 with a transmitter ID that starts with `8` | **Yes** | The same |
| Anubis G6 | **Yes** | The same |
| Other Dexcom G6 and ONE transmitters | No | |
| Any Dexcom in **Coexistence Mode** | No | |
| Libre 2 and Libre 2 Plus from Europe | **Yes** | Only one of them is connected, so you have to change over |
| Libre 3 and Libre 3 Plus | **Yes** | The same |
| Libre 2 and Libre 2 Plus from outside Europe | No | |
| MiaoMiao, Bubble and Medtrum | No | |

You also need:

- an Apple Watch **Series 4 or newer** with **watchOS 10** or newer. You don't need a Watch with mobile data.
- **Master** selected on the iPhone. It doesn't work for followers.
- the sensor already working on your iPhone.

## Before you depend on it

Please read this first, because the Watch is a small device and it has limits:

- watchOS decides when an app can run in the background. There can be gaps, especially if you use other apps on the Watch.
- It uses more battery. Charge the Watch before you go out.
- The Watch only has **three** types of alarm and you have to enable them. It doesn't have all of the alarms of your iPhone.
- Bluetooth does **not** go through water. You will not receive readings whilst you are swimming.

**Always try it at home for some time before you go out without your iPhone.** And take a blood glucose meter with you.

Choose your sensor to continue:

- [Dexcom Direct to Watch](#dexcom-direct-to-watch)
- [Libre Direct to Watch](#libre-direct-to-watch)

<a id="how-readings-move"></a>
<a id="upload-watch-readings-to-nightscout"></a>
<a id="upload-watch-readings-to-cloud-services"></a>

## What happens with the readings of the Watch?

- The Watch doesn't need the internet to receive the readings.
- It keeps them and sends them to your iPhone when you come back.
- If the Watch has Wi-Fi or mobile data, it can also send them to **Nightscout** or **Dexcom Share**, so that your family can still see them. See [Dexcom cloud uploads](#dexcom-cloud-uploads) or [Libre cloud uploads](#libre-cloud-uploads).

## Dexcom Direct to Watch

A Dexcom sensor can be connected to more than one device. The iPhone and the Watch will both receive the readings.

### Before you start with Dexcom

- Check that **Home** on the iPhone has a recent reading.
- With a G7, ONE+ or Stelo, you must be using **Primary Mode** with the correct pairing code. See [Dexcom G7, ONE+ and Stelo](../connect/dexcomG7OnePlusStelo.md).
- With a G6 or an Anubis, see [Dexcom G6 and ONE](../connect/dexcomG5G6One.md).

<a id="bluetooth-slots"></a>

### Dexcom Bluetooth slots

The sensor has several "doors", called *slots*. Each device needs its own.

| Slot | Normally used by | Use it for the Watch? |
| --- | --- | --- |
| **Slot 1 (Medical device)** | A Dexcom receiver or a pump | Only with a normal G6, and only if you **don't** have a receiver or a pump |
| **Slot 2 (Mobile app)** | Your iPhone | No |
| **Slot 3 (Watch)** | A smartwatch, with a G7, ONE+ or Stelo | **Yes** |
| **Slot 3 (Anubis extra)** | Only exists on an Anubis | **Yes** |

!!! warning
    If you use a **pump** that receives the glucose from the sensor, never choose the slot that it needs. The pump could stop receiving readings.

### Add the Dexcom Watch connection

1. On the iPhone, open **Devices** and select your sensor.
2. Select **Direct to Watch**.
3. Choose the slot and select **Add Watch connection**.
4. Open xDrip4iOS on the Watch and swipe to **Direct to Watch**.
5. If the Watch asks you to pair, accept it.
6. Keep the Watch close to the sensor and wait for up to 5 minutes.
7. Check that there is a **new reading on the Watch**.

![Dexcom Direct to Watch setup showing the available Bluetooth slots](../img/screenshots/ios/direct-to-watch-no-connection.jpg)

You still start, stop and calibrate the sensor on the iPhone.

<a id="pause-collection-or-test-the-connection"></a>
<a id="collection-controls-and-testing"></a>

### Pause or resume Dexcom collection

If you always have your iPhone with you, you can pause the Watch to save its battery. Open **Direct to Watch** on either device and select **Pause Collection**. The iPhone will continue as normal.

Select **Resume Collection** before you go out. You can also do both by tapping three times quickly on the glucose in the Watch app.

![Dexcom Watch screen showing Collecting and Pause Collection](../img/screenshots/watch/direct-to-watch-collecting-live.png)

### Check Dexcom readings and alerts

Open **Direct to Watch** on the Watch and then **Connection details**. You will see the sensor, the iPhone and how many readings are waiting to be sent to it. In **Collected Readings** you can see each reading with its time.

The alarms of the Watch are in **Direct to Watch > Alerts**:

| Alarm | When it sounds |
| --- | --- |
| **Urgent Low** and **Low** | With the same values and hours that you have on your iPhone |
| **Missed Readings** | If there hasn't been a new reading for more than 20 minutes |

They only work when the Watch is collecting and it has been **away from the iPhone** for more than one minute. When the iPhone is close, it is the iPhone that gives you the alarms.

!!! important
    There is **no** High alarm and no Fast Drop alarm on the Watch. Please remember this when you go out without your iPhone.

### Dexcom cloud uploads

If you want your family to see your readings whilst you are away:

1. Set up [Nightscout](../services/nightscout.md) or [Dexcom Share](../services/dexcomShare.md) on the iPhone and check that it works.
2. Open **Devices**, select the sensor and then **Direct to Watch > Upload Readings**.
3. Enable **Allow cloud upload**.

The Watch only sends them when the iPhone isn't close, so that they are not sent twice. It needs Wi-Fi or mobile data. If you have an upload schedule, it is also used by the Watch.

### If the Dexcom Watch reading is old

- Is it paused? Open **Direct to Watch** on the Watch.
- Is the Watch close to the sensor? Your body blocks Bluetooth, so it helps to wear the Watch on the same side as the sensor.
- Are the iPhone and the Watch using **different** slots?
- Is it the first time? Wait for at least 5 minutes.

If the readings come and go when both devices are close, test the Watch alone. On the iPhone, open **Direct to Watch > Testing and Logs** and enable **Disable iPhone Collection**. Wait for a new reading on the Watch. **Don't forget to turn it off again**, because the iPhone will not receive readings from the sensor until you do.

If nothing else works, select **Reset connection** on the Watch and pair it again.

## Libre Direct to Watch

A Libre sensor can only be connected to **one** device. You have to move the connection from the iPhone to the Watch before you leave, and move it back when you return.

### Before you start with Libre

- Check that **Home** on the iPhone has a recent reading.
- With a Libre 2 or a Libre 2 Plus, **Algorithm Type** must be **Native Algorithm**.
- Libre 2 sensors from outside Europe don't work. Check **Security generation** in the device screen if you are not sure. It must be 1.

### Switch a Libre sensor between iPhone and Watch

**Before you leave home:**

1. On the iPhone, open **Devices**, select the sensor and then **Direct to Watch**.
2. The first time, select **Add Watch connection**.
3. Open xDrip4iOS on the Watch and keep its screen on.
4. On the iPhone, select **Switch to Watch**.
5. **Wait until there is a new reading on the Watch.**
6. Now you can leave.

**When you come back:**

1. Keep both devices close to you.
2. Select **Switch to iPhone**.
3. Wait until there is a new reading on the iPhone.

!!! warning
    You must do this **before** you leave. If you go out without doing it, the Watch can't take the connection because it needs the iPhone to be close.

You can also change over from the Watch by tapping three times quickly on the glucose. Open xDrip4iOS on the iPhone when you do this.

If you use [Glucose Adjustments](../use/glucoseAdjustments.md), the Watch uses the same values. You can't change them until you go back to the iPhone.

### Check Libre readings and alerts

Open **Direct to Watch** on the Watch to see the connection and how many readings are waiting to be sent to the iPhone. In **Collected Readings** you can see each reading with its time.

The alarms are the same as for Dexcom. In **Direct to Watch > Alerts** you can enable **Urgent Low**, **Low** and **Missed Readings**. They only work when the Watch is collecting and it has been away from the iPhone for more than one minute. There is **no** High alarm.

### Libre cloud uploads

1. Set up [Nightscout](../services/nightscout.md) or [Dexcom Share](../services/dexcomShare.md) on the iPhone and check that it works.
2. Open **Devices**, select the sensor and then **Direct to Watch > Upload Readings**.
3. Enable **Allow cloud upload**.
4. Switch the sensor to the Watch.

The Watch needs Wi-Fi or mobile data, and it only sends the readings when the iPhone isn't close.

### If the Libre switch is incomplete

- Put both devices together and open xDrip4iOS on both of them. Keep the screen of the Watch on.
- If you can't select **Switch to Watch**, check that the iPhone has a recent reading and that you have added the Watch connection.
- If you started from the Watch and it doesn't finish, try it from the iPhone.
- If you want to stop it, select **Cancel switch**.

The change has only finished when you see a **new reading** on the device that you have switched to.

## If you need help

On the iPhone, open **Direct to Watch > Testing and Logs** to get the log of the Watch. Then read [How to ask for help](../troubleshoot/reportingIssues.md).
