# Widgets and Live Activities

You don't have to open xDrip4iOS every time that you want to see your glucose. In this page, we will go through the different ways to see it on the lock screen, the Home Screen of your iPhone and in the car.

| | Widget | Live Activity |
| --- | --- | --- |
| Where you can see it | Home Screen, lock screen and StandBy | Lock screen, Dynamic Island, StandBy, CarPlay and the Smart Stack of the Watch |
| How fast it is updated | iOS decides. It can be some minutes late. | With each new reading |
| How long it lasts | Always | Up to about 8 hours, unless the app renews it |
| Works for followers | Yes, if **Keep-alive** is enabled | Only with a **Heartbeat** |

!!! warning
    Both of them can show an old value if there is a problem. **Always check the time.** They are only a way of seeing your glucose and they don't replace your alarms.

## Add a widget

**On the Home Screen:**

1. Hold your finger on an empty place until the icons move.
2. Select **Edit** and then **Add Widget**.
3. Search for **xDrip4iOS**.
4. Choose the size and select **Add Widget**.

**On the lock screen:**

1. Hold your finger on the lock screen and select **Customise**.
2. Select **Lock Screen** and then the place for the widgets.
3. Choose **xDrip4iOS**.

If you are a follower and you see **Keep-alive Disabled** in the widget, the app isn't allowed to update it. Open **Settings > Data Source** and choose another option. See [Background updates](../connect/follower.md#background-updates).

## Live Activity

A Live Activity stays on your lock screen and changes with each new reading. If your iPhone has a Dynamic Island, you will also see it at the top of the screen.

1. Open **Settings > Alerts and Notifications > Notifications**.
2. Enable **Live Activity**.
3. Choose the **Style**: Minimal, Normal or Large.
4. Go back to **Home** and wait for a new reading.

![Live Activity switch, style selection, and layout preview in Notifications settings](../img/screenshots/ios/notification-settings-live-activity.png)

If you are a **Master**, it will work straight away. If you are a **Follower**, you need a [Heartbeat device](../connect/followerHeartbeat.md).

You can also turn it on and off from [Quick Show/Hide](../use/quickShowHide.md). With **IOB/COB**, you can include the active insulin and carbs in the Large style.

### Why does it disappear?

Apple only lets a Live Activity run for about **8 hours**. After that, iOS stops it.

xDrip4iOS can start a new one, but only when you **open the app**. If you open it a few times per day, you will never notice this. It's a good idea to open it before you go to sleep.

If you rarely open the app, you can create an automation in Apple's **Shortcuts** app with the action **Restart Live Activity**. See [Siri, Shortcuts, and quick actions](shortcuts.md).

If it never appears, check that Live Activities are allowed in your iPhone Settings for xDrip4iOS.

## Sensor warm-up

When you start a new sensor, the Live Activity shows **Sensor warming up** and the time when it will be ready.

With a Dexcom, you can then see **Warm-up complete** and **Waiting for first reading…** for a few minutes. This is normal.

## CarPlay style

If your iPhone has **iOS 26** or newer, you can see the Live Activity on the screen of your car. You don't need to install anything in the car.

Open **Settings > Alerts and Notifications > Notifications**. With the Live Activity enabled, you will see the **CarPlay** section with two options:

- **Chart** shows the glucose, the trend and a small chart. This is the default.
- **Basic** shows only the glucose and the trend, but much bigger.

![CarPlay style selection and preview in Notifications settings](../img/screenshots/ios/notification-settings-carplay.png)

We would recommend **Basic** if you just want to have a quick look.

Apple uses the same design for the **Smart Stack** of the Apple Watch, so both of them will change.

!!! warning
    Keep your eyes on the road. If you don't feel well, stop the car in a safe place and check your glucose. You can also use [Speak Glucose](speakGlucose.md) to hear the values.

## StandBy

When you charge your iPhone on its side, iOS can show the clock and your widgets in full screen. This is called **StandBy** and it's great for the bedside table.

There are two options for this in [Advanced Settings](../use/advancedSettings.md):

- **StandBy Big Numbers** shows the glucose as large as possible.
- **StandBy Night Mode** allows a version with high contrast for the night.

## If the value is old

1. Open xDrip4iOS and look at **Home**. If this value is also old, the problem isn't in the widget. See [No readings or disconnections](../troubleshoot/connectionProblems.md).
2. If **Home** is recent, wait for the next reading.
3. If a Live Activity doesn't change, turn it off and on again in **Quick Show/Hide**.
4. If a widget never changes, remove it and add it again.
