# Troubleshooting

Don't worry, most of the problems are easy to fix. In this page, we will help you to find the correct instructions.

!!! danger "Your health comes first"
    If you don't have readings, or if a value doesn't match how you feel, **check your glucose with a blood glucose meter now**. You can fix the app later.

## What is the problem?

| What you see | Go to |
| --- | --- |
| There are no readings, or they are old, and I use **my own sensor** | [No readings or disconnections](connectionProblems.md) |
| There are no readings, or they are old, and I **follow** somebody | [Follower and service problems](follower.md) |
| The readings stop when the iPhone is locked | [Alarms and background operation](background.md) |
| An alarm didn't sound | [Alarms and background operation](background.md) |
| **Home** is correct, but the widget or the Live Activity is old | [Widgets and Live Activities](../display/widgetsLiveActivities.md#if-the-value-is-old) |
| **Home** is correct, but the Watch is old | [Apple Watch](../display/appleWatch.md#if-the-watch-value-is-old) |
| The value is very different from my meter | [Is my sensor wrong?](#is-my-sensor-wrong) |
| The readings don't arrive in Nightscout | [Nightscout](../services/nightscout.md#if-it-doesnt-work) |
| The app doesn't open | [The app doesn't open](#the-app-doesnt-open) |
| Something else | [How to ask for help](reportingIssues.md) |

## Try this first

1. Look at the **time** of the last reading on **Home**. If it is less than 5 minutes old, everything is working.
2. Open the app and leave it on the screen for 10 minutes, with the iPhone close to the sensor.
3. Check that Bluetooth and the internet are switched on.
4. **Restart your iPhone.** Turn it off and on again, and then open xDrip4iOS. This fixes a lot of Bluetooth problems.
5. Open **Settings > Troubleshooting > Activity Log** to see what has happened.

## What not to do

- **Don't delete the app.** You would lose all of your history and settings, and it nearly never fixes the problem.
- **Don't delete your sensor** from **Devices** straight away. You might need a code to add it again.
- **Don't stop your sensor.** With some of them, you will not be able to start it again.
- **Don't change many things at once.** Change one, wait for 10 minutes and see what happens.

If you really need to do one of these, create a [backup](../use/dataManagement.md) first.

## Is my sensor wrong?

A sensor and a meter are never exactly the same. As a guide, if your meter says 100 mg/dL, a sensor between 80 and 120 is normal. When you are high, the difference can be bigger.

The difference is also normal if:

- your glucose is **changing quickly**. The sensor is several minutes behind your blood.
- it is the **first day** of the sensor
- you have been **lying on the sensor**. This can cause a false low.

Wash your hands and check again when your glucose is stable. If it is always wrong, see [Do I need Glucose Adjustments?](../use/glucoseAdjustments.md#do-i-need-this) or change the sensor.

Some medicines, such as high doses of paracetamol or vitamin C, can also affect some sensors. Check the instructions of yours.

## The app doesn't open

The most common reason is that your build has **expired**.

- With **TestFlight**, each build works for 90 days. Open the TestFlight app and install the new one. See [Install with TestFlight](../install/testflight.md).
- With **Xcode** and a free Apple account, it only works for 7 days. Build it again.

**Don't delete the app.** When you install the new build, all of your data will still be there.
