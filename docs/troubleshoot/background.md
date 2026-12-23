# Alarms and background operation

Use this page if xDrip4iOS works correctly when it is open, but your alarms don't sound or your readings stop when you lock the iPhone.

## Is the reading itself recent?

Firstly, open xDrip4iOS and look at **Home**.

If the reading is **not** recent even when the app is open, this is not a background problem. Go to [No readings or disconnections](connectionProblems.md) and fix that first.

If it **is** recent, then let's continue.

## Check your iPhone

1. In your iPhone **Settings**, check that **Notifications** are allowed for xDrip4iOS.
2. Check that the iPhone is not in silent mode.
3. Check that no Focus, such as Sleep or Do Not Disturb, is active. If you need one, allow xDrip4iOS in it.
4. Check the volume.
5. Check that the sound isn't playing through headphones, a speaker or your car.
6. Turn off Low Power Mode and try again.

## Never force-close the app

Many people close their apps by swiping them away because they think that it saves battery. **Do not do this with xDrip4iOS.** If you do, it can't receive readings or check your alarms until you open it again.

You also need to open xDrip4iOS once after you restart your iPhone and enter your passcode.

## Check the alarm

1. Open [Snooze](../use/snooze.md) and check that the alarm is not snoozed.
2. Open **Settings > Alerts and Notifications > Alarms** and check that the alarm is enabled and that the value is correct for this time of day.
3. Check that its **Alarm Type** is enabled and has a sound.
4. Use both of the tests in **Test Alarm Volume**.

If you hear one test but not the other, **Override Mute** or your iPhone volume is the reason. See [Hear your alarms during the night](../use/alertsAndNotifications.md#hear-your-alarms-during-the-night).

!!! note
    A test only proves that the sound works now. It does not prove that an alarm will arrive when the app is in the background.

## If you are a follower

A follower has no Bluetooth sensor to wake the app, so iOS puts it to sleep much more easily. This is controlled by **Settings > Data Source > Keep-alive**.

![Keep-alive options in Follower mode](../img/screenshots/ios/follower-keep-alive-options.png)

- If it is set to **Disabled**, you will **not** receive any glucose alarms. Change it.
- If it is set to **Normal** and the readings still stop, try **Aggressive**.
- If **Aggressive** doesn't work well enough, try **Continuous**. It uses the most battery.
- If you use **Heartbeat**, check that the device is connected and close to your iPhone.

A phone call or another app that plays sound can interrupt this. xDrip4iOS will try to start again on its own, but check the time of the last reading if you are not sure.

See [Background updates](../connect/follower.md#background-updates) for an explanation of each option.

## Widgets, Apple Watch and Live Activities

These are updated separately from the app, and iOS decides when. This means that they can be a few minutes behind.

Always compare the **time** of the reading with **Home**. If **Home** is correct but the widget isn't, wait a few minutes. If it still doesn't change, remove it and add it again.

If you see **Keep-alive Disabled** in a widget or on your Watch, you are a follower and the app can't update in the background. Change **Keep-alive** as we explain above.

If you use [Direct to Watch](../display/directToWatch.md), your Watch receives the readings directly from the sensor. In this case, check the status on the Watch and not on the iPhone.

## Still not working?

Record what happens in the [Activity Log](activityLog.md) and then read [How to ask for help](reportingIssues.md).
