# Siri, Shortcuts, and quick actions

You can ask Siri for your glucose and also use xDrip4iOS in Apple's **Shortcuts** app.

## Ask for the latest glucose

Say something like:

> Hey Siri, what is my glucose in xDrip4iOS?

Siri will tell you the last value and the trend. It also works when the iPhone is locked, or if you ask from your headphones or your car.

If the reading is more than **7 minutes** old, Siri will tell you how old it is. If it is more than **30 minutes** old, Siri will say that there are no recent values.

Say the name of the app, because if you don't, Siri could look for the answer somewhere else.

!!! note
    Anybody who is close to your iPhone can ask for your glucose, even if it is locked. If you don't want this, you can turn off Siri on the lock screen in your iPhone Settings.

## Use the Shortcuts app

1. Open Apple's **Shortcuts** app.
2. Create a new shortcut and search for **xDrip4iOS**.
3. Choose the action.

| Action | What it does |
| --- | --- |
| **What's my glucose level** | Tells you the last value |
| **Enable Speak Readings** | Turns on [Speak Glucose](speakGlucose.md) |
| **Disable Speak Readings** | Turns off Speak Glucose |
| **Restart Live Activity** | Starts the [Live Activity](widgetsLiveActivities.md) again |

### Some ideas for automations

An automation runs a shortcut by itself when something happens. You can create one in the **Automation** tab of the Shortcuts app.

- **In the car:** when CarPlay connects, run **Enable Speak Readings**. When it disconnects, run **Disable Speak Readings**.
- **During the night:** every day at 23:00 and 06:00, run **Restart Live Activity**, so that it is still there when you wake up.
- **When you exercise:** when you start a workout, run **Enable Speak Readings**.

Select **Run Immediately** when you create it. Otherwise, iOS will ask you every time.

If you have a schedule in **Speak Glucose**, it is still used. If you enable the readings outside of those hours, you will not hear anything.

## App-icon quick action

Hold your finger on the xDrip4iOS icon and select **Speak readings** or **Stop speaking readings**.

![The xDrip4iOS Home Screen quick-action menu with Speak readings available](../img/screenshots/ios/app-icon-quick-action-speak.png)

This turns the option on or off. You will hear the next reading and not the one that you have now.
