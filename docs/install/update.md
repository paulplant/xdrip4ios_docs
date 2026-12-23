# Update and back up

Update xDrip4iOS through the same distribution path used for installation.

## Before an update

- Open **Settings**, scroll to **Data Management**, and select **Create Backup**.
- Confirm that the new build comes from the same trusted publisher or your own source configuration.
- Keep Nightscout or another independent data path available if continuity is important.
- Do not delete the current app to install an update unless the publisher explicitly requires it.

![Settings screen with Create Backup under Data Management](../img/screenshots/ios/data-management-options.png)

*Create a backup before installing the update.*

Installing over the existing app with the same bundle identifier normally preserves app data. Deleting the app removes its local data and settings.

For backup contents, encryption, and restore choices, see [Data Management](../use/dataManagement.md).

## TestFlight

Open TestFlight and install the new build. TestFlight displays the expiry of the installed build. After updating, open xDrip4iOS and check that **Home** still receives current readings. Confirm alerts and sharing services that you rely on.

## Source build

Pull the latest source, preserve `xDripConfigOverride.xcconfig`, review changes, and build with the same bundle identifier and signing configuration. See [Build from source](build.md).

!!! important
    If an update appears as a second app, stop before deleting either copy. Check the bundle identifier and publisher configuration first. Deleting the original app can remove its local history and settings.

## After an update

1. Open xDrip4iOS.
2. Confirm the version under **Settings > About xDrip4iOS**.
3. Confirm the current glucose and timestamp.
4. Confirm Bluetooth or follower status.
5. Test important alerts and integrations.
6. Open the Watch app, widgets, and Live Activity if you use them.

![Settings screen showing the installed xDrip4iOS version and build](../img/screenshots/ios/about-version-build.png)

*Check the installed version and build under **Settings > About xDrip4iOS**.*

## Changes since 7.2.0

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

- [Libre 2 and Libre 2 Plus](../connect/libre2.md) setup adds supported Gen 2 sensors, automatic model detection, and the option to start a new sensor from the app.
- [Direct to Watch](../display/directToWatch.md) lets you switch between iPhone and Watch with compatible Gen 1 Libre 2 and Libre 2 Plus sensors, and with Libre 3 and Libre 3 Plus. The Watch can recover missing readings from the current collection session when the sensor still has them.
- [Dexcom G7, ONE+, and Stelo](../connect/dexcomG7OnePlusStelo.md) recover available missed readings on the iPhone and use the verified Bluetooth name for Watch discovery. The app can identify Anubis transmitters in Coexistence Mode.
- [NovoPen](../connect/novoPen.md) scans recorded insulin doses and lets you review them before importing. [CareSens Dual](../connect/careSensDual.md) imports glucose checks and blood ketones over Bluetooth. You can also enter ketones manually in Treatments.
- [Devices](../use/devices.md) groups CGM choices and can hide inactive devices. [Libre or Generic heartbeat setup](../connect/followerHeartbeat.md#libre-or-generic) can list nearby devices and asks for confirmation before connecting.
- [Glucose Adjustments](../use/glucoseAdjustments.md) aligns the glucose trend, displayed change, and fast-change alarms with displayed readings. [Calibration](../use/sensor.md#when-calibration-is-available) validates entered values and restores the initial calibration request for single-point calibration.
- [Data Management](../use/dataManagement.md) includes more sensor and Watch reading history in backups, supports encrypted backups of account details on their own, and can delete calibration history separately.
- [Issue Reports](../troubleshoot/reportingIssues.md#detailed-issue-reports) include recent crash diagnostics when iOS has supplied them. Follower background audio can restart after an interruption. Home refreshes when you return to the app, and the Watch keeps its chart history locally.
