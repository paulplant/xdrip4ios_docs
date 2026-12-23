# Libre 3 / 3 Plus

In this page, we will go through how to connect a Libre 3 or a Libre 3 Plus directly to xDrip4iOS.

Please read the page until the end **before** you scan the sensor. There are three different ways to connect it, and you need to choose the correct one.

!!! warning "Legal and safety notice"
    Libre 3 support is not from Abbott. xDrip4iOS includes independently developed open-source work from [RoundWhiteDiscKit](https://github.com/airedev326/RoundWhiteDiscKit). Both projects are independent. They are not made by, affiliated with, endorsed, sponsored, reviewed, or supported by Abbott Laboratories, Abbott Diabetes Care, or any of their affiliates.

    FreeStyle Libre, Libre, and related names and marks are trademarks of Abbott. They are used here only to identify compatible sensors.

    This feature is experimental. It is not a medical device and has not been approved or cleared by a regulator. Do not use it for treatment or dosing decisions. Confirm readings with approved equipment when necessary and follow the official instructions for your sensor. Do not contact Abbott for support with xDrip4iOS.

## What changes when you do this?

A Libre 3 can only talk to **one** app at a time. When xDrip4iOS connects to it, the Libre app **stops receiving readings**. This means that:

- the alarms of the Libre app will no longer work
- people who follow you with LibreLinkUp will no longer see your readings
- LibreView will not have your new data.

Set up your [alarms](../use/alertsAndNotifications.md) and [sharing](../use/sharingAndServices.md) in xDrip4iOS straight after you connect.

If you want to keep the Libre app working, don't connect the sensor directly. You can use xDrip4iOS as a follower of [LibreLinkUp](libreLinkUp.md) instead.

## Before you start

You will need:

- a Libre 3 or a Libre 3 Plus
- an iPhone with **NFC**. An iPad can't scan the sensor.
- the internet, for the first scan
- Bluetooth switched on and allowed for xDrip4iOS
- **Master** selected in **Settings > Data Source**.

## Which way should I choose?

Open **Devices > + > CGM** and select **Libre 3 / 3 Plus**. You will see three options.

![The three Libre 3 setup choices in xDrip4iOS](../img/screenshots/ios/libre3-setup-methods.png)

| Your situation | Select |
| --- | --- |
| The sensor is new and it has never been started | **Start a new sensor** |
| The sensor is running, it was started with xDrip4iOS and you have the Receiver ID | **Connect using Receiver ID** |
| The sensor is running and it was started with an official Libre app | **Import from original app** |

The **Receiver ID** is a code with eight characters that belongs to the sensor. It is like a key. Without it, nobody can connect to a sensor that has already been started.

If you have a choice, we would recommend that you start your next sensor with xDrip4iOS. It is the easiest option.

## Start a new sensor

1. Put on the sensor.
2. Select **Start a new sensor** and then **Scan Sensor with NFC**.
3. Hold the **top** of the iPhone against the sensor until the scan has finished.
4. Keep xDrip4iOS open until it says that it is connected.
5. Wait for the warm-up to finish. This takes about one hour.
6. Check that there is a new reading on **Home**.

### Save your Receiver ID

**Please don't skip this.** Select the sensor in **Devices**, then select **Receiver ID** to copy it. Save it somewhere outside xDrip4iOS, for example in the Notes app.

You will need it if you delete the app, change your iPhone or have to connect the sensor again. A backup of xDrip4iOS does **not** include it. If you lose it, you might not be able to use the rest of the sensor.

You can delete it when the sensor has finished, because the next sensor will need its own.

## Connect using Receiver ID

1. Select **Connect using Receiver ID**.
2. Enter the eight characters exactly as you saved them.
3. Select **Scan Sensor with NFC** and scan the sensor.

![Libre 3 setup with Connect using Receiver ID selected](../img/screenshots/ios/libre3-receiver-id.png)

*The grey text is only an example. Enter your own Receiver ID.*

The sensor will not be restarted. You keep the same end date and there is no new warm-up.

## Import from original app

This option is experimental. xDrip4iOS uses your Libre account to work out the Receiver ID.

1. Select **Import from original app**.
2. In **App used**, select the app that started the sensor, **FreeStyle Libre 3** or **Libre by Abbott**. Be careful, because it will not work if you choose the wrong one.
3. Enter your **Account ID**. If you don't know it, and most people don't, select **I don't know my Account ID** and log in with your Libre account.
4. Disable the **Bluetooth** permission of the Libre app in your iPhone Settings.
5. Select **Scan Sensor with NFC** and scan the sensor.

![Libre 3 setup with Import from original app selected](../img/screenshots/ios/libre3-original-app-import.png)

You must use the account of the person who **wears** the sensor. A LibreLinkUp or care-giver account will not work.

Your password is only used once to find the Account ID. xDrip4iOS does not save it.

## After connecting

You will receive a new reading every minute. If you leave your iPhone in another room, the missing readings can be recovered when you come back.

Select the sensor in **Devices** to see its start and end dates, serial number, firmware and Receiver ID.

If you want to leave your iPhone at home, you can also [change the sensor over to your Apple Watch](../display/directToWatch.md#switch-a-libre-sensor-between-iphone-and-watch).

## Libre 3 credentials

To scan a sensor, the app needs to download a small file that we call the *credentials*. This is done automatically before your first scan. You don't need the internet after that to receive readings.

If the app says that the credentials are unavailable:

1. Check your internet connection.
2. Select **Retry download**.
3. Wait until it has finished and then scan the sensor.

You can also open **Settings > Advanced Settings > Libre 3 Credentials** and select **Download Latest Credentials**. You will see all of the versions that you have downloaded. Leave the newest one selected, unless we ask you to change it. A different version is only used the next time that you scan and it doesn't affect the sensor that you are using.

## CamAPS

If CamAPS is using your Libre 3, xDrip4iOS **can't** connect to it. Please don't try to take the connection from CamAPS, because it needs the sensor to control your insulin. See [Using xDrip4iOS with CamAPS](camAPS.md).

## If the sensor does not connect

| Problem | What to do |
| --- | --- |
| The scan fails | Take off the phone case. Hold the top of the iPhone against the sensor and don't move it. |
| The app says that the sensor has already been started | You selected **Start a new sensor**. Go back and choose one of the other two options. |
| The app says that the sensor has not been started | Go back and select **Start a new sensor**. |
| The scan works, but there are no readings | Check that Bluetooth is disabled for the Libre app, also on any other phone that you used with this sensor. |
| The import doesn't work | Check **App used** and that you used the account that started the sensor. |

If it still doesn't work, go to [No readings or disconnections](../troubleshoot/connectionProblems.md).
