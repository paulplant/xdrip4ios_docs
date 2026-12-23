# Follower mode

In this page, we will go through how to use xDrip4iOS to follow another person, such as your child, your partner or somebody that you care for.

In **Follower** mode, your iPhone does not connect to a sensor. The readings make this journey:

1. The sensor sends a reading to the phone of the person who wears it.
2. That phone sends the reading to an online service, such as Nightscout or Dexcom Share.
3. xDrip4iOS downloads the reading from that service to your iPhone.

If any of these steps fails, you will not receive new readings. This is why you should **always check how old the reading is** and not just the value.

!!! warning
    Both your iPhone **and** the phone that sends the readings need an internet connection. Do not use it as the only way to find out that somebody is low.

## Before you start

You will need:

- a sensor that is already working and sending readings to one of the services below
- the account or site details for that service

If the readings are **not** arriving at the service yet, fix that first. xDrip4iOS can only show what the service has.

| Service | What you need to follow |
| --- | --- |
| [Nightscout](nightscoutFollower.md) | The address of the Nightscout site, and a token if the site is protected |
| [LibreLinkUp or LibreLinkUp Russia](libreLinkUp.md) | A LibreLinkUp account that has been invited to follow the person |
| [Dexcom Share](dexcomShareFollower.md) | The Dexcom account of the person who wears the sensor |
| [Shared Calendar](sharedCalendar.md) | A calendar that the other phone writes to and shares with you |
| [CareLink](careLink.md) | A CareLink account with access to the person's data |
| [Medtrum EasyView](medtrumEasyView.md) | An EasyView account with access to the person's data |

## Switch to Follower

!!! important
    Only do this on the phone that will **follow**. If this iPhone is connected to a sensor, changing to **Follower** will stop that sensor in xDrip4iOS and disconnect it. The app will ask you to confirm first.

1. Open **Settings > Data Source**.
2. In **Master or Follower**, select **Follower**.
3. In **Data Source**, select the service that you want to use.
4. Select **Status** and enter the details that the service asks for.
5. Go back to **Home** and wait for a reading to appear.

![Select Follower in the Data Source settings](../img/screenshots/ios/master-follower-choice.png)

![Follower services available in Data Source settings](../img/screenshots/ios/follower-service-choices.png)

Do you see a recent reading on **Home**? If **yes**, then let's continue, because there is one more thing that you must check. If **not**, go to [Follower problems](../troubleshoot/follower.md).

## Background updates

**Keep-alive** is the most important setting for a follower.

When you lock your iPhone or open another app, iOS puts xDrip4iOS to sleep to save battery. Whilst it is asleep, it cannot download readings and it cannot warn you about a low or a high. **Keep-alive** is how we try to keep it awake.

You can find it in **Settings > Data Source > Keep-alive**.

![Keep-alive options in Follower mode](../img/screenshots/ios/follower-keep-alive-options.png)

| Option | What it does | Battery use |
| --- | --- | --- |
| **Disabled** | Nothing. The app sleeps when it is not on the screen. **You will not receive any glucose alarms.** | Very low |
| **Normal** | Plays a very short silent sound every few seconds so that iOS lets the app keep running. | Noticeable |
| **Aggressive** | The same as **Normal**, but more often. | High |
| **Continuous** | Plays silent sound all of the time. | Highest |
| **Heartbeat** | Uses a Bluetooth device near your iPhone to wake the app. | Very low |

You will not hear the silent sound.

!!! warning
    Do **not** use **Disabled** if you need alarms. With this option, xDrip4iOS will not raise low, high or **Missed Readings** alarms, even when the app is open on the screen.

### Which one should I use?

Start with **Normal**. This is the default option and it should be fine for most people.

If you find that readings stop arriving when the phone is locked, try **Aggressive**. Only use **Continuous** if **Aggressive** doesn't work well enough for you.

If you have a suitable Bluetooth device that is always near your iPhone, **Heartbeat** uses much less battery. You must add the device first, as we explain in [Follower Heartbeat devices](followerHeartbeat.md). If the device is not close to your iPhone, the app will not wake up.

None of these options can **guarantee** that the app stays awake. iOS always has the final decision. Never force-close xDrip4iOS, because this stops all of them.

### Test it

Please don't skip this.

1. Check that **Missed Readings** is enabled in **Settings > Alerts and Notifications > Alarms**.
2. Lock your iPhone and leave it for at least one hour. Do **not** open xDrip4iOS during this time.
3. Check if you received a **Missed Readings** alarm.

If you did **not** receive one, new readings were arriving whilst the phone was locked. That's what we want. If you did receive one, either the app went to sleep or the service had no new readings. Check the service first and then try the next **Keep-alive** option.

Don't use the chart to decide if the test worked. When you open the app, it can download the readings that it missed, so the chart might look perfect even if the app was asleep.

Do the same test overnight before you rely on it.

## What is different in Follower mode?

- You cannot start, stop or calibrate a sensor. This must be done on the phone of the person who wears it.
- Live Activities only work with **Heartbeat**.
- With **Disabled**, the Home Screen widgets show **Keep-alive Disabled** instead of a glucose value. We do this so that nobody treats an old value as a new one.

## Pump and treatment information

If the person uses a pump or records their insulin and carbs, you might be able to see this too. Leave **Pump & Treatments** set to **Automatic** and xDrip4iOS will use the best available source. Select **None** if you don't want to see it.

This information can only come from Nightscout or CareLink.

## Send the readings to another Nightscout site

You can also send the readings that you download to a different Nightscout site. Most followers don't need this.

If you do use it, **do not** send them back to the same site that you are following. Check that the readings are arriving correctly on **Home** before you enable it.
