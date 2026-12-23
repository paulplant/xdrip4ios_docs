# Follower Heartbeat devices

When you are a follower, iOS wants to put xDrip4iOS to sleep to save battery. A **heartbeat** is a nearby Bluetooth device that wakes the app up from time to time. Each time that it wakes up, it has a chance to check for new readings.

!!! important
    A heartbeat does **not** give you glucose readings. They always come from the service that you follow, such as Nightscout or LibreLinkUp.

## When should I use it?

Think about using a heartbeat if:

- you are a follower **and** you have a suitable Bluetooth device close to **your** iPhone during the day and the night, or
- you want to use [Live Activities](../display/widgetsLiveActivities.md) as a follower, because they need it.

If the person that you follow is not close to you, their sensor can't be your heartbeat. In this case, use **Normal**. See [Background updates](follower.md#background-updates).

The advantage is that it normally uses less battery than the other options.

If you are a **Master**, you don't need any of this. Your own sensor already wakes the app.

## Choose a heartbeat device

![Choose a Follower Heartbeat device family](../img/screenshots/ios/follower-heartbeat-family-choices.png)

| Option | Use it for... |
| --- | --- |
| **Libre/Generic** | A Libre sensor or another Bluetooth device that sends data regularly |
| **Dexcom G7/ONE+/Stelo** | One of these sensors |
| **OmniPod** | A pod with Bluetooth |

## Set it up

1. Set up [Follower mode](follower.md) first and check that **Home** shows recent readings whilst the app is open.
2. Open **Devices > + > Follower Heartbeat** and choose your type of device.
3. Follow the instructions for your device below.
4. Wait until it connects.
5. Open **Settings > Data Source > Keep-alive** and select **Heartbeat**. **Don't forget this step.** The heartbeat does nothing until you select it here.

### Libre or Generic

1. Force-close the app that normally uses the device, such as the Libre app. This is the one time when force-closing an app is a good idea.
2. Select your device from **Nearby Devices**. The Libre devices are at the top of the list.
3. Check the name and confirm.
4. When it has connected, you can open the other app again if you need it.

If your device is not in the list, select **Manual Entry** and write the name exactly as it is shown in your iPhone **Settings > Bluetooth**.

![Libre/Generic heartbeat before scanning or connecting](../img/screenshots/ios/follower-heartbeat-libre-generic.png)

Some devices only allow one app to be connected. If the other app stops working, delete the heartbeat and use a different **Keep-alive** option. This is especially important if that app gives you alarms or controls your insulin.

#### Subscription mode

- **Single** listens to only one of the Bluetooth channels of the device. Leave it like this.
- **All** listens to all of them. Only try this if your device doesn't wake the app often enough.

The change is used the next time that the device connects.

### Dexcom G7, ONE+, or Stelo

Enter the name of the sensor as it is shown in your iPhone **Settings > Bluetooth**. It starts with `DX`.

The Dexcom app must be working with this sensor on the same iPhone. When you change the sensor, you will have to add the heartbeat again with the new name.

### OmniPod

Keep the pod close to the iPhone whilst the app is scanning. Your pod is still controlled by its normal system. xDrip4iOS only listens and it can't change your insulin.

When you change the pod, check that the heartbeat has connected to the new one.

## Check that it is working

1. Check that **Home** has a recent reading.
2. Lock the iPhone and don't touch it for 20 minutes.
3. Look at the glucose value on a [widget](../display/widgetsLiveActivities.md) or at your notifications. Have they been updated?

You can also open the heartbeat in **Devices** to see its connection and **Signal Strength**.

If it is **not** working, change **Keep-alive** back to **Normal** until you find the problem.

## Battery use and limitations

- The app only wakes up when the device sends something. If the device is out of range or it runs out of battery, **the updates will stop**.
- iOS decides if the app can run each time, so nobody can guarantee the exact moment of each update.
- You still need the internet to download the readings.

Test it during the day for some time before you depend on it at night.
