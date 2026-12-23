# Update and back up

In this page, we will go through how to update xDrip4iOS without losing your settings or your readings.

We would always recommend that you use the latest version. The makers of the sensors change things from time to time, and an old version of the app might stop working with a new sensor.

## Before an update

1. Check that you have a recent [backup](../use/dataManagement.md). Open **Settings**, scroll to **Data Management** and select **Create Backup**.
2. Choose a good moment. **Don't** update just before you go to sleep, or whilst your glucose is low or changing quickly.
3. Have your blood glucose meter close by, in case your readings take some time to come back.

![Settings screen with Create Backup under Data Management](../img/screenshots/ios/data-management-options.png)

!!! warning
    **Never delete the app before you update it.** If you delete it, you will lose your readings, treatments and settings. The new version must be installed over the old one.

## How do I update?

Use the same method that you used to install it.

| You installed it with... | How to update |
| --- | --- |
| TestFlight | Open the **TestFlight** app and select **Update**. See [Install with TestFlight](testflight.md). |
| The browser build | A new build is made for you automatically. Install it from the **TestFlight** app. |
| Xcode on a Mac | Download the new code and build it again. See [Update a source build](build.md#update-a-source-build). |

## After an update

1. **Open xDrip4iOS.** Don't skip this, because the app might not start by itself after an update.
2. Go to **Settings > About xDrip4iOS** and check the version.
3. Wait for a new reading on **Home**. This can take 5 to 10 minutes.
4. Test one of your alarms.
5. If you use the Watch app, open it once on the Watch.

![Settings screen showing the installed xDrip4iOS version and build](../img/screenshots/ios/about-version-build.png)

You do not need to stop your sensor or connect it again.

## If you see two xDrip4iOS apps

This means that the new one was built by a different person or with a different identifier, so iOS thinks that it is another app.

**Don't delete anything yet.** The old app still has all of your data. Create a backup in the old one, restore it in the new one, and only delete the old app when everything is working correctly.

## Changes since 7.2.0

This is a list of the changes in each version. You only need to read it if you are interested in what is new.

### Version 7.2.1 (build 4235)

- [Glucose Adjustments](../use/glucoseAdjustments.md) separates offset, curve adjustment, and smoothing, and adds warnings and offset limits.
- [Treatments](../use/treatments.md) accepts half-unit basal injections. Treatment dates and filters can load without blocking the interface during Nightscout updates.
- Dexcom code entry puts the [camera and photo options](../use/sensor.md#scan-a-dexcom-g6-sensor-label) first. Setup and diagnostic screens link directly to the relevant online guides.
- [Issue Reports](../troubleshoot/reportingIssues.md#detailed-issue-reports) can include Direct to Watch logs and can be sent by email or shared through another app.
- Alarm audio can recover after an interruption. [Sensor expiry reminders](../use/alertsAndNotifications.md#sensor-expiry-reminders) reschedule when the deadline changes. Opening the app can renew a [Live Activity](../display/widgetsLiveActivities.md) that is nearing its limit.

### Version 7.3.0 (build 4236)

- [Direct to Watch](../display/directToWatch.md#upload-watch-readings-to-cloud-services) can upload to Nightscout and Dexcom Share. The Watch shows each service's upload status.
- [Glucose Adjustments](../use/glucoseAdjustments.md) has independent smoothing for previous readings and the latest reading. [OS-AID Share](../services/osAidShare.md#glucose-adjustments-and-shared-values) requires an explicit opt-in to share a smoothed latest reading.
- [Libre 2 Plus EU 84](../connect/libre2.md) is supported. A new sensor start is blocked when a native [Dexcom G6-family transmitter](../connect/dexcomG5G6One.md#sensor-sessions) has expired. A LibreLinkUp fix prevents duplicate polling after reopening the app.
- [Glucose Readings](../use/glucoseReadings.md#delete-readings) restores multi-select deletion and requests removal of matching Apple Health samples. Chart colours follow the displayed mmol/L values.
- [Treatments](../use/treatments.md#add-a-treatment) has wider entry fields and checks that meter values are within the accepted range.
- Sensor health warnings can wrap on [Home](../use/home.md). A revised noise indicator appears on Home, in Noise History, and in detailed Live Activities. The current Live Activity keeps updating if iOS declines to start a replacement.

### Version 7.4.0 (build 4237)

- [Libre 2 and Libre 2 Plus](../connect/libre2.md) setup adds Gen 2 sensors from the United States, Canada, Australia, and Latin America, automatic model detection, and the option to start a new sensor from the app. Gen 2 readings have some [sharing and Apple Watch limits](../connect/libre2.md#gen-2-differences).
- [Direct to Watch](../display/directToWatch.md) lets you switch between iPhone and Watch with Gen 1 Libre 2 and Libre 2 Plus sensors, and with Libre 3 and Libre 3 Plus. The Watch can recover missing readings from the current collection session when the sensor still has them.
- [Dexcom G7, ONE+, and Stelo](../connect/dexcomG7OnePlusStelo.md) recover available missed readings on the iPhone and use the verified Bluetooth name for Watch discovery. The app can identify Anubis transmitters in Coexistence Mode.
- [NovoPen](../connect/novoPen.md) scans recorded insulin doses and lets you review them before importing. [CareSens Dual](../connect/careSensDual.md) imports glucose checks and blood ketones over Bluetooth. You can also enter ketones manually in Treatments.
- [Devices](../use/devices.md) groups CGM choices and can hide inactive devices. [Libre or Generic heartbeat setup](../connect/followerHeartbeat.md#libre-or-generic) can list nearby devices and asks for confirmation before connecting.
- [Glucose Adjustments](../use/glucoseAdjustments.md) aligns the glucose trend, displayed change, and fast-change alarms with displayed readings. [Calibration](../use/sensor.md#when-calibration-is-available) validates entered values and restores the initial calibration request for single-point calibration.
- [Data Management](../use/dataManagement.md) includes more sensor and Watch reading history in backups, supports encrypted backups of account details on their own, and can delete calibration history separately.
- [Issue Reports](../troubleshoot/reportingIssues.md#detailed-issue-reports) include recent crash diagnostics when iOS has supplied them. Follower background audio can restart after an interruption. Home refreshes when you return to the app, and the Watch keeps its chart history locally.
