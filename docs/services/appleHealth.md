# Apple Health

xDrip4iOS can save your glucose readings in the Apple **Health** app. This is useful if you want to see them together with your activity and sleep, or if you use another app that reads your glucose from Health.

It only works in one direction. xDrip4iOS **writes** to Health, but it doesn't read anything from it.

## Enable Apple Health

1. Open **Settings > Sharing and Services > Apple Health**.
2. Turn on **Enable**.
3. When iOS asks you, allow xDrip4iOS to write **Blood Glucose**.
4. Wait for a new reading.
5. Open the Health app, search for **Blood Glucose** and check that it is there.

![Apple Health settings before Health access is enabled](../img/screenshots/ios/apple-health-settings.png)

Only the new readings are saved. Your older history is not added.

## If the readings don't appear

- **Did you say no when iOS asked you?** Open the Health app, select your picture, then **Apps** and **xDrip4iOS**, and allow it.
- **Is there a recent reading on Home?** If **not**, fix this first.
- **Do you use a Libre 2 from outside Europe?** In version 7.4.0, these readings are not sent to Apple Health. See [Gen 2 differences](../connect/libre2.md#gen-2-differences).

## Duplicate data

If you also use the app of your sensor, it could be saving the same readings. Health doesn't delete duplicates, but it does choose which app is more important.

In the Health app, open **Blood Glucose > Data Sources & Access** to see all of the apps. It's best to leave only one of them saving your glucose.

## How often is it saved?

One reading every **5 minutes**, even if your sensor sends one every minute. This is enough for nearly everybody.

If you really need all of them, enable **Frequent HealthKit Writes** in [Advanced Settings](../use/advancedSettings.md). HealthKit is just the technical name of Apple Health.

## Delete readings

If you turn off the option, the readings that are already in Health stay there.

If you [delete a reading](../use/glucoseReadings.md#delete-readings) in xDrip4iOS whilst this option is enabled, the app also asks Health to delete it. It can only delete the readings that it has saved itself.
