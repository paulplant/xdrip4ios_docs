# Siri, Shortcuts, and quick actions

xDrip4iOS provides Siri and Shortcuts actions for the latest glucose and Speak Glucose. It also provides a Live Activity restart action and an app-icon quick action for spoken readings.

## Ask for the latest glucose

Use Siri with a phrase such as `What is my glucose in xDrip4iOS?` The action reads the latest stored glucose, describes its trend, and can show a short chart.

If the latest stored reading is more than seven minutes old, the response includes its age. If it is more than thirty minutes old, the response says that no recent glucose value is available.

## Use the Shortcuts app

To add an action, open Apple's **Shortcuts** app, create or edit a shortcut, search for `xDrip4iOS`, and select the action you want. Run it once and check the response or the changed setting in xDrip4iOS. The available actions include:

- **What's my glucose level**
- **Enable Speak Readings**
- **Disable Speak Readings**
- **Restart Live Activity**.

The two speech actions change only the **Speak Glucose** main switch. They keep the language, interval, trend, delta, and daily schedule. They affect subsequent readings and do not immediately speak the current glucose value.

These separate enable and disable actions are suitable for personal automations because running the same action again does not reverse the intended state. The daily speech schedule still applies after speech is enabled.

You can use **Restart Live Activity** in a personal automation when iOS regularly ends a Live Activity. Frequent automation does not override iOS background or ActivityKit limits.

!!! info
    A shortcut uses the latest reading stored by xDrip4iOS. It does not make the CGM or follower service produce a fresh reading. Check the age included in the response.

## App-icon quick action

Press and hold the xDrip4iOS icon on the Home Screen. Tap **Speak readings** to turn speech on. When speech is already on, the menu offers **Stop speaking readings** instead.

![The xDrip4iO5 Home Screen quick-action menu with Speak readings available](../img/screenshots/ios/app-icon-quick-action-speak.png)

This quick action changes the **Speak Glucose** setting. It does not speak the current reading immediately.

## Privacy and age

The glucose shortcut is allowed while the device is locked so that Siri can answer. Consider who can hear or request the response. Always check the spoken or displayed reading age.
