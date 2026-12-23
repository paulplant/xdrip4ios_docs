# Alerts and Notifications

In this page, we will go through how to set up your alarms, choose how they sound and decide what you want to see in the xDrip4iOS notifications.

Most of the alarms are already enabled when you install the app. You should still check them before you rely on them, because the default values might not be right for you.

!!! warning
    xDrip4iOS **cannot guarantee** that an alarm will sound. A closed app, a flat battery, a lost Bluetooth or internet connection, or an iPhone setting can all stop it. Always keep using the safety methods recommended for your CGM system.

## Before you start

Firstly, make sure that iOS allows xDrip4iOS to send you notifications. In your iPhone **Settings**, open the xDrip4iOS entry, select **Notifications** and check that **Allow Notifications** is enabled. If it isn't, nothing that you change inside xDrip4iOS will help.

![iOS Notifications permission for xDrip4iOS, with Allow Notifications off](../img/screenshots/ios/ios-notifications-permission.png)

*In this example the permission is off, so no alarm can be shown.*

## How alarms work

There are two parts to every alarm:

- the **Alarm** decides **when** you are warned. For example, when your glucose is below 70 mg/dL.
- the **Alarm Type** decides **how** you are warned. For example, with a loud sound that repeats until you answer it.

You can use the same Alarm Type for many alarms.

It is also useful to know the following:

- Glucose alarms are checked every time a new reading arrives. If there are no readings, there are no glucose alarms. This is why **Missed Readings** is so important.
- Only **one** alarm is raised for each reading. If more than one alarm is due, the app uses this order: **Fast Drop**, **Very Low** or **Low**, **Fast Rise**, **Very High** or **High**, calibration reminder, transmitter battery, iPhone battery.
- The same alarm is not raised again for at least 5 minutes.
- A reading that arrives late, for example after you were out of range, does not raise an alarm for something that has already passed.

## Alarms

You can find them in **Settings > Alerts and Notifications > Alarms**.

![The Alarms settings page with alarm types, alarm schedule, health warnings, and volume tests](../img/screenshots/ios/alarm-settings.png)

These are the alarms and the values that they have when you first install the app:

| Alarm | You are warned when... | Default value | Enabled |
| --- | --- | --- | --- |
| **Very Low** | glucose is below the value | 50 mg/dL (2.8 mmol/L) | Yes |
| **Low** | glucose is below the value | 70 mg/dL (3.9 mmol/L) | Yes |
| **High** | glucose is above the value | 170 mg/dL (9.4 mmol/L) | Yes |
| **Very High** | glucose is above the value | 250 mg/dL (13.9 mmol/L) | Yes |
| **Fast Drop** | glucose falls by more than the value between two readings | 10 mg/dL (0.6 mmol/L), only when below 120 mg/dL (6.7 mmol/L) | Yes |
| **Fast Rise** | glucose rises by more than the value between two readings | 10 mg/dL (0.6 mmol/L), only when above 160 mg/dL (8.9 mmol/L) | Yes |
| **Missed Readings** | no new reading has arrived for this time | 30 minutes | Yes |
| **Calibration Reminder** | your last calibration is older than this time | 24 hours | Yes |
| **Transmitter Battery Low** | the battery is below the value | Depends on the device | Yes |
| **Phone Battery Low** | the iPhone battery is below the value and it is not charging | 10% | Yes |
| **Sensor/Transmitter Failure** | the sensor or transmitter reports that it has failed | No value | Yes |
| **Not Looping** | your AID system has not completed a loop for this time | 30 minutes | **No** |
| **Sensor Ending Soon** | the sensor is close to its expected end | 24 hours before | **No** |
| **Expected Sensor Expiry** | the sensor reaches its expected end | No value | **No** |

An AID system is an app or pump that adjusts insulin automatically, such as Loop, Trio or AndroidAPS.

!!! important
    The coloured lines on the chart are **not** your alarm values. They come from [Glucose Ranges](glucoseRanges.md). If you change one, the other does not change.

### Change an alarm

1. Open **Settings > Alerts and Notifications > Alarms** and select the alarm.
2. Change the value and choose the **Alarm Type**.
3. Go back. The app will ask if you want to **Save** or **Discard Changes**.
4. Select **Save**.

If you don't want an alarm, disable it. You can enable it again later and your values will still be there.

### Use different values during the day and night

Let's imagine that you want to be warned below 70 mg/dL during the day but only below 60 mg/dL at night. You can do this by adding a second entry to the same alarm.

The first entry always starts at midnight. Each new entry has its own **Apply from** time, and it is used until the next one starts. After the last one, everything begins again at midnight.

![The default glucose alarm schedule](../img/screenshots/ios/alarm-schedule.png)

If you disable an alarm, you disable all of its entries. If you delete one of the later entries, only that part of the day is removed.

**Sensor/Transmitter Failure**, **Sensor Ending Soon** and **Expected Sensor Expiry** are about something that happens once, so you can't give them different values during the day.

### Missed Readings

This alarm warns you when your readings stop. Without it, a disconnected sensor could look like a quiet night.

Please keep it enabled. If you use Follower mode, it will only work if **Keep-alive** is **not** set to **Disabled**. See [Background updates](../connect/follower.md#background-updates).

### Transmitter battery

Each family of devices measures its battery in a different way, so there is a separate value for each one. The app shows you which one you are changing, such as **(G6)** or **(G7)**.

| Device | Default value |
| --- | --- |
| Dexcom G6 and ONE | 270 (the voltage B value of the transmitter) |
| Dexcom G7, ONE+ and Stelo | 215 (the voltage B value of the sensor) |
| MiaoMiao and Bubble | 20% |

For Dexcom, the app waits until the transmitter or sensor has been running for 6 hours before it uses this alarm.

There is **no** battery alarm for Libre 2 Gen 2, Libre 3 or Medtrum.

### Sensor expiry reminders

These two reminders help you to avoid a surprise when your sensor finishes. Both of them are disabled when you install the app.

- **Sensor Ending Soon** warns you before the sensor is expected to finish. Set **Hours before expiry** to a whole number between 1 and 48.
- **Expected Sensor Expiry** warns you when that time arrives.

They only work if xDrip4iOS knows when your sensor should finish. If you change your sensor, or you change **Maximum Sensor Days** for an Anubis transmitter, the app plans the reminders again for you.

### Not Looping

This alarm is for people who use an AID system that sends its information to Nightscout. It warns you when the system has not completed a loop for the number of minutes that you choose.

You will need Nightscout to be enabled in xDrip4iOS and the **AID Type** set to your system. See [AID Type](../services/nightscout.md#aid-type).

If the information in Nightscout is itself too old, **this alarm will not sound**, because xDrip4iOS can't know what your system is doing. Use **Missed Readings** and the alarms of your AID system as well.

## Alarm Types

Open **Settings > Alerts and Notifications > Alarms > Alarm Types** to change how your alarms sound and behave.

![The default Alarm Type editor with sound, vibration, mute, and snooze controls](../img/screenshots/ios/alarm-type-default.png)

| Option | What it does | Default |
| --- | --- | --- |
| **Enabled** | If you disable this, the alarms that use this type will **not** warn you | On |
| **Name** | The name that you will see when you choose it for an alarm | |
| **Vibrate** | The iPhone vibrates as well as playing the sound | On |
| **Sound** | The normal iOS sound, one of the xDrip4iOS sounds, or no sound | iOS Sound |
| **Override Mute** | Plays the sound even if your iPhone is in silent mode | **Off** |
| **Repeat Sound** | Repeats the sound until you answer or snooze the alarm | Off |
| **Allow Snooze Via Notification** | Lets you snooze from the notification without opening the app | On |
| **Default Snooze Time** | The snooze time that is used by the notification and suggested in the app | 60 minutes |

Select **Preview Alert** to hear your choices.

You can't delete an Alarm Type if an alarm is still using it. Choose a different type for that alarm first.

### Hear your alarms during the night

This is very important. **Override Mute** is off by default. If your iPhone is in silent mode or a Focus such as Sleep is active, you might **not** hear your alarms.

To make an alarm that will wake you up:

1. Create a new Alarm Type, for example `Night`.
2. Choose one of the xDrip4iOS sounds. Don't use the iOS sound.
3. Enable **Override Mute**.
4. Enable **Repeat Sound**.
5. Choose this Alarm Type for your **Very Low** and **Low** alarms.

**Repeat Sound** only works if **Override Mute** is enabled **and** you have chosen an xDrip4iOS sound.

!!! warning
    **Override Mute** and **Repeat Sound** do not work for **Missed Readings**, **Sensor Ending Soon** or **Expected Sensor Expiry**. These are planned in advance and are played by iOS, so they always follow the silent mode, Focus and volume of your iPhone. If you need to hear them, do not leave your iPhone in silent mode, and allow xDrip4iOS in the Focus that you use at night.

### Test the volume

At the bottom of **Alarms** you will find **Test Alarm Volume** with two tests:

- **When Silent Mode is enabled** uses the volume of an Alarm Type that has **Override Mute** on.
- **When Silent Mode is disabled** uses the volume of an Alarm Type that has **Override Mute** off. **Missed Readings** always uses this one.

Please try both. The two volumes can be different, and you change them with the volume buttons whilst the test is playing.

These tests only check the sound. They do not prove that an alarm will arrive when the app is in the background. To check that, leave your iPhone locked for a few hours and look at your notifications.

## Large Snooze Screen

When an alarm sounds and you open the app, the snooze screen uses very large buttons. If you prefer the normal size, disable **Large Snooze Screen**. See [Snooze](snooze.md#large-snooze-screen).

## Sensor health warnings

xDrip4iOS can detect when the signal of your sensor is behaving strangely. You will see a warning at the top of **Home** when it finds:

- a lot of sensor noise for a long time
- a signal that is flat and doesn't change
- a temporary problem reported by the sensor
- a sensor or transmitter that has failed.

Select the warning to see more information. When you have read it, you can close it.

If you also want an iOS notification for the first three, enable **Sensor Health Warnings** in **Settings > Alerts and Notifications**. A failure uses the **Sensor/Transmitter Failure** alarm instead.

## Reading notifications

Not everything has to be an alarm. xDrip4iOS can also show your normal readings on the lock screen or on the app icon. Open **Settings > Alerts and Notifications > Notifications**.

| Option | What it does |
| --- | --- |
| **Glucose Notifications** | Shows a notification with your glucose value |
| **Notification Interval** | The minimum time between two of these notifications. It does **not** affect your alarms. |
| **Live Activity** | Shows your glucose on the lock screen and in the Dynamic Island |
| **App Badge** | Shows your glucose value on the app icon |
| **App Badge x10** | For mmol/L users. An app icon can't show decimals, so 9.4 is shown as 94. |

![Notifications settings with the Live Activity preview enabled](../img/screenshots/ios/notification-settings-live-activity.png)

*The values in the preview are only examples. They are not your glucose.*

There are three sizes of Live Activity: **Minimal**, **Normal** and **Large**. You can also choose to show IOB and COB if this information is available. IOB is the insulin that is still active in your body, and COB is the carbohydrates that you haven't absorbed yet.

In Follower mode, Live Activities only work with a [heartbeat device](../connect/followerHeartbeat.md).

If you have iOS 26 or later, you can also choose how the Live Activity looks in CarPlay. **Chart** shows a small chart. **Basic** shows a bigger glucose value without the chart. Apple uses the same design in the Smart Stack of the Apple Watch, so this will change too.

![The CarPlay chart style preview in Notifications settings](../img/screenshots/ios/notification-settings-carplay.png)

See [Widgets and Live Activities](../display/widgetsLiveActivities.md) for more information.

!!! tip
    Press and hold a glucose notification to see the value, the trend and a small chart without opening the app.

## If an alarm doesn't sound

Let's check the most common reasons, in this order:

1. Is there a recent reading on **Home**? If **not**, fix the connection first. Without readings there are no glucose alarms.
2. Is the alarm snoozed? Open [Snooze](snooze.md) and check.
3. Is the alarm enabled, and is the value correct for this time of day?
4. Is its **Alarm Type** enabled, and does it have a sound?
5. Is your iPhone in silent mode, or is a Focus active? If **yes**, check **Override Mute**.
6. Is the iPhone connected to headphones, a car or a speaker? The sound could be playing there.
7. If you are a follower, is **Keep-alive** set to **Disabled**? If **yes**, change it.

If none of this helps, continue with [Alarms and background operation](../troubleshoot/background.md).
