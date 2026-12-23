# Permissions and background operation

iOS will ask for your permission before xDrip4iOS can use Bluetooth, send notifications and so on. In this page, we will go through what each permission is for and how to fix it if you said no by accident.

| Permission | You need it for... | What happens without it |
| --- | --- | --- |
| **Bluetooth** | Sensors, transmitters, heartbeat devices and M5Stack | No readings from your sensor |
| **Notifications** | Alarms and glucose notifications | **No alarms on the lock screen** |
| **NFC** | Scanning a Libre 2, a Libre 3 or a NovoPen | iOS doesn't ask you. It only works on an iPhone. |
| **Calendars** | Calendar Share and Shared Calendar | These two features don't work |
| **Health** | Apple Health | No readings in Apple Health |
| **Contacts** | Contact Image | No glucose value in your contact |
| **Camera** | Scanning a Dexcom label | You must type the code |

If you say no to one of them, the rest of the app will still work.

## Change a permission

1. Open your iPhone **Settings**. Not the settings of xDrip4iOS.
2. Find **xDrip4iOS**. In recent versions of iOS, it is inside **Apps**.
3. Enable what you need and go back to xDrip4iOS.

![iOS app settings for xDrip4iOS, with Notifications off and Live Activities on](../img/screenshots/ios/ios-app-settings-permissions.png)

*In this example, the notifications are off, so the alarms would not be shown.*

## Bluetooth

Without this, xDrip4iOS can't connect to your sensor. If the permission is off, you will see a warning in the **Devices** tab.

You can also find it in **Settings > Privacy & Security > Bluetooth** on your iPhone.

Bluetooth must also be switched on. If you turn it off in the iPhone Control Centre, iOS only disconnects some devices until the next day, so use the iPhone Settings if you want to be sure.

## Notifications

This is the most important one. If you don't allow notifications, you will not see or hear your alarms when the iPhone is locked.

Select **Allow Notifications** and enable **Lock Screen**, **Banners** and **Sounds**.

If you use a Focus, such as Sleep or Do Not Disturb, you must also allow xDrip4iOS in that Focus. You can do this in your iPhone **Settings > Focus**.

## NFC

NFC is the small antenna at the top of the iPhone that reads a sensor when you hold it close. You need it to set up a Libre 2 or a Libre 3. After the first scan, xDrip4iOS uses Bluetooth and you don't need to scan again.

An iPad does not have NFC.

## Calendars

[Calendar Share](../services/calendarShare.md) and [Shared Calendar](../connect/sharedCalendar.md) need **Full Access**. If you only allow the app to add events, they will not work.

## Keep the app running

xDrip4iOS needs to run in the background to receive your readings and check your alarms. You don't have to keep it on the screen, but you do need to help a little:

- **Do not force-close the app.** If you swipe it away, it stops completely until you open it again.
- **Open it after a restart.** When your iPhone restarts, or iOS is updated during the night, open xDrip4iOS once.
- **Be careful with Low Power Mode.** It can delay what apps do in the background.
- **Charge your iPhone during the night.** A phone without battery can't wake you up.

Followers have one more setting that they must check, which is **Keep-alive**. See [Background updates](../connect/follower.md#background-updates).
