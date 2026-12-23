# Frequently asked questions

## The app

### Is xDrip4iOS free?

Yes, and it always will be. It is made by volunteers. You might have to pay Apple for a developer account if you build it yourself. See [Install xDrip4iOS](install/install.md).

### Why isn't it in the App Store?

It is an open-source community project that is not approved as a medical device. This is why you have to install it with TestFlight or build it yourself.

### Is it a medical device?

**No.** It doesn't replace the approved app of your sensor, your blood glucose meter or your diabetes team. You use it at your own risk.

### Is there a version for Android?

No. There is an app for Android called **xDrip+**, but it is a different project and these instructions are not valid for it.

### Does it send my data to anybody?

No, unless you enable a service such as Nightscout. Your readings are stored on your iPhone.

### Why does TestFlight say that the build will expire?

Every TestFlight build stops working after **90 days**. This is a rule from Apple. Install the new build before this happens. See [Install with TestFlight](install/testflight.md).

### Can I delete the app and install it again?

You can, but you will **lose all of your data**. Create a [backup](use/dataManagement.md) first.

## My sensor

### Which sensors can I use?

See the list of [compatible sensors](index.md#compatible-sensors).

### Will I lose days if I connect a sensor that is already running?

No. It isn't restarted and there is no new warm-up. See [Add a direct CGM device](connect/cgm.md).

### Can I use the Dexcom app at the same time?

Yes, with a G6, ONE, G7, ONE+ or Stelo. Choose **Coexistence Mode** and leave the Dexcom app running. See [Dexcom G6 and ONE](connect/dexcomG5G6One.md) or [Dexcom G7, ONE+ and Stelo](connect/dexcomG7OnePlusStelo.md).

### Can I use the Libre app at the same time?

Not for the readings in real time. A Libre sensor can only be connected to one app by Bluetooth. If you want to keep the Libre app, use xDrip4iOS as a [LibreLinkUp follower](connect/libreLinkUp.md).

### Can I use it with CamAPS?

With a Dexcom sensor, **yes**. With a Libre, **no**. See [Using xDrip4iOS with CamAPS](connect/camAPS.md).

### Can I use a Medtronic, Eversense, GlucoMen or Dexcom G4?

You can't connect to them directly. With Medtronic, you can follow [CareLink](connect/careLink.md). The others only work if their readings are already in Nightscout.

### Why does my Dexcom always say Waiting?

This is normal. It only connects for a few seconds every 5 minutes to save its battery. If the reading on **Home** is recent, everything is fine.

### Do I need to calibrate?

Most people don't. See [When calibration is available](use/sensor.md#when-calibration-is-available).

### Why is the value different from my meter?

A small difference is normal, especially when your glucose is changing quickly. See [Is my sensor wrong?](troubleshoot/index.md#is-my-sensor-wrong)

### Does my sensor stop if I delete it from Devices?

No. It is only removed from the app.

### Can I make my sensor last for longer?

No. xDrip4iOS can't change how long a sensor works. The only exception is the [Anubis](connect/dexcomG5G6One.md#anubis-g6-transmitters) transmitter, which is a modified Dexcom G6 transmitter.

## Alarms

### Will the alarms sound if my iPhone is in silent mode?

Not by default. You have to enable **Override Mute** in the Alarm Type. See [Hear your alarms during the night](use/alertsAndNotifications.md#hear-your-alarms-during-the-night).

### Why didn't my alarm sound?

There are several possible reasons. The most common ones are that it was snoozed, that there were no readings or that the iPhone was in silent mode. See [Alarms and background operation](troubleshoot/background.md).

### Can I use different alarms for the day and the night?

Yes. Each alarm can have different values and sounds for different hours. See [Alerts and Notifications](use/alertsAndNotifications.md).

### Do I have to keep the app open?

No, it works in the background. But **don't swipe it away**, because it will stop completely.

## Following another person

### Can several people follow the same person?

Yes. With Nightscout there is no limit in xDrip4iOS. With the other services, it depends on their rules.

### Do I need Nightscout?

No. You can also use LibreLinkUp, Dexcom Share, CareLink, Medtrum EasyView or a [Shared Calendar](connect/sharedCalendar.md).

### Why does it use more battery than on the other phone?

Because the app must be kept awake to check for new readings. See [Background updates](connect/follower.md#background-updates).

### What is a Follower Heartbeat device?

It is a Bluetooth device that is close to **your** iPhone and that helps to keep the app awake. It doesn't provide any readings. See [Follower Heartbeat devices](connect/followerHeartbeat.md).

## Apple Watch and widgets

### Can I leave my iPhone at home?

Yes, with some sensors. See [Direct to Watch](display/directToWatch.md).

### Why is the value on my watch face old?

Apple limits how often an app can update the watch face. Tap on it to open the Watch app and see the newest value. See [Why complication updates can be delayed](display/appleWatch.md#why-complication-updates-can-be-delayed).

### Why does the Live Activity disappear?

Apple stops it after about 8 hours. Open xDrip4iOS from time to time to renew it. See [Widgets and Live Activities](display/widgetsLiveActivities.md#why-does-it-disappear).

### Can I use a Garmin or a Fitbit?

Not directly, but there are other ways. See [Other smartwatches](display/otherSmartwatches.md).

## My data

### How do I move to a new iPhone?

Create a backup on the old one and restore it on the new one. Then connect your sensor again. Follow the steps in [Move to a new iPhone](use/dataManagement.md#move-to-a-new-iphone).

### How can I create a report for my doctor?

Open **Statistics** and select **Generate Report**. See [Create a PDF report](use/statistics.md#create-a-pdf-report).

### Why do I only have 90 days of history?

This is the default, so that the app runs quickly. You can keep up to 365 days. See [Data Retention](use/dataManagement.md#data-retention).
