# Speak Glucose

xDrip4iOS can speak current glucose information through the iPhone audio system.

![Speak Glucose before it is enabled](../img/screenshots/ios/speak-glucose-settings-off.png)

The language, speech details, and interval controls appear after you turn on **Enable**. The screenshot shows the initial screen before these choices are available.

To set up speech:

1. Open **Settings > Sharing and Services > Speak Glucose**.
2. Turn on **Enable** to show the speech options.
3. Choose the language, introduction, trend, delta, and interval.
4. Select **Preview Speak Glucose** to hear an example and check the iPhone's volume and audio route.
5. If you want speech only during set hours, enable **Schedule** and choose the start and end times.
6. Leave **Enable** on, then check that a new reading is spoken during an active schedule period.

The settings control:

- **Speak Glucose**, which is the main on or off switch
- the speech language
- **Speak Introduction**, which includes the opening words before the glucose value
- whether trend is spoken
- whether delta is spoken
- the speech interval
- an optional daily schedule.

The interval controls how often a reading is spoken. It does not change how often xDrip4iOS receives or stores readings.

![Speak Glucose controls after the main switch is enabled](../img/screenshots/ios/speak-glucose-settings-on.png)

This simulator example shows where the speech controls appear. The selected values are not recommendations.

Select **Preview Speak Glucose** to hear one example using the current language and speech choices. The preview does not enable automatic spoken readings or change the interval.

!!! tip
    If the preview works but no later reading is spoken, check the main switch, daily schedule, speech interval, whether a new reading arrived, and the current audio route before changing the language.

## Daily schedule

Enable **Schedule** to speak readings only between **Enable at** and **Disable at**. The schedule repeats every day using the iPhone's local time. It can cross midnight.

The status shows **Active** when speech is currently allowed. **Inactive** means that **Speak Glucose** is on but the current time is outside the schedule. It does not indicate an error.

![An enabled daily schedule showing Inactive outside its 09:00 to 22:00 hours](../img/screenshots/ios/speak-glucose-schedule-inactive.png)

The time range in this simulator example is only to show how the status changes. Choose hours that fit your own routine.

The schedule does not turn on **Speak Glucose**. Turning off the main switch disables the schedule controls but keeps their saved times. The schedule status then reads **Disabled**.

## Quick controls

Use **Quick Show/Hide** to enable or disable **Speak Glucose** without returning to Settings. You can also press and hold the xDrip4iOS Home Screen icon and select **Speak readings** or **Stop speaking readings**.

The Shortcuts app provides **Enable Speak Readings** and **Disable Speak Readings** actions. They change only the main switch and keep the schedule and other speech settings. They affect subsequent readings and do not immediately speak the current value. See [Siri, Shortcuts, and quick actions](shortcuts.md).

The selected speech language is independent of the documentation language. Test pronunciation and units after changing the glucose unit or language.

Speech uses the current audio route. It can play through headphones, a vehicle, a speaker, or another connected device. Consider privacy before enabling it in public or shared environments.

If nothing is heard, confirm that **Home** has a current reading, check that the schedule status is **Active**, check the selected interval, and review the current iPhone audio route and volume.
