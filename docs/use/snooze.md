# Snooze

In this page, we will go through how to silence your alarms for a while, and what will still happen when they are silenced.

Snoozing an alarm means that xDrip4iOS will not raise it again until the time you choose has passed. It does not fix whatever caused the alarm. If you snooze a **Low** alarm, you are still low.

!!! warning
    Before you snooze anything, check the glucose value **and** how old it is. If the value on **Home** is grey and crossed out, it is more than 11 minutes old and you should not trust it.

## Snooze one alarm

Let's imagine that you have treated a low and you don't need to hear the alarm again for the next 30 minutes.

1. Select the Snooze button in the toolbar at the top of **Home**. You will see all the alarms that you have enabled.
2. Find the alarm and switch it on. This means that you are switching on the *snooze*, not the alarm.
3. In **Select Snooze Time**, choose how long you want it to be silent.
4. Select **OK**.

![Select a snooze duration for one alarm](../img/screenshots/ios/snooze-duration-picker.png)

The alarm will now show the time when the snooze will finish. After that, it will work as normal again. You don't need to do anything else.

If you change your mind, just open the same screen and switch the snooze off.

You can choose from 10 minutes up to 1 week. We would recommend that you use the shortest time that makes sense. It is very easy to forget about an alarm that you snoozed two days ago.

## Alarms that are snoozed together

This is important, so please read it carefully.

xDrip4iOS checks **Very Low** and **Low** together, and it always checks the most serious one first. It does the same with **Very High** and **High**. This means that:

| If you snooze... | This is also silenced | This will still sound |
| --- | --- | --- |
| **Very Low** | **Low** | |
| **Low** | | **Very Low** |
| **Very High** | **High** | |
| **High** | | **Very High** |

If you want to keep a safety net, snooze only **Low** and leave **Very Low** active. If you snooze **Very Low**, you will not be warned about **any** low value until the snooze finishes, unless **Fast Drop** is enabled and your glucose is falling quickly enough to raise it.

All of the other alarms are snoozed one by one.

## Snooze All

**Snooze All** silences all of the alarms on this screen at the same time. This can be useful if you are in the cinema or in an exam and somebody else is watching your values.

1. Open the Snooze screen and enable **Snooze All**.
2. Choose how long you need. It will suggest 6 hours, so change this if you need less.
3. Select **OK**.

The screen will show **All alarms are snoozed!** and the time remaining. Switch **Snooze All** off when you want your alarms back.

!!! warning
    **Snooze All** also silences **Missed Readings**. If your readings stop whilst **Snooze All** is active, you might not be told about it, even after the snooze has finished. When you switch your alarms back on, always check that **Home** is showing a new reading.

## Alarms that cannot be snoozed

These are not shown on the Snooze screen and **Snooze All** does not silence them:

- **Sensor/Transmitter Failure**
- **Sensor Ending Soon**
- **Expected Sensor Expiry**

**Sensor Ending Soon** and **Expected Sensor Expiry** are disabled when you first install the app. You can change this in **Settings > Alerts and Notifications > Alarms**.

## Snooze from a notification

You can also snooze an alarm directly from its notification, without opening the app. Press and hold the notification and select **Snooze**.

You will not be asked for how long. It will use the **Default Snooze Time** of that Alarm Type, which is 60 minutes unless you have changed it.

If you don't see the **Snooze** option, open **Settings > Alerts and Notifications > Alarms > Alarm Types**, select the Alarm Type and check that **Allow Snooze Via Notification** is enabled.

## Large Snooze Screen

When an alarm sounds and you open the app, you will see a snooze screen with very large buttons. They are easier to select quickly, for example in the middle of the night.

If you prefer the normal size, disable **Large Snooze Screen** in **Settings > Alerts and Notifications > Alarms**. This only changes the size. Your alarms will work in exactly the same way.

## If an alarm doesn't sound

Firstly, open the Snooze screen and check that the alarm is not snoozed.

If it is **not** snoozed, then let's check the alarm itself in [Alerts and Notifications](alertsAndNotifications.md).
