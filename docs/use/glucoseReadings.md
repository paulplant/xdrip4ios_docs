# Glucose Readings

Here you can see every glucose reading that xDrip4iOS has received, check its details and delete it if it is wrong. Select the **Glucose Readings** button at the top of **Home**.

![Glucose Readings with no stored entries for the selected day](../img/screenshots/ios/glucose-readings-empty.png)

*If there are no readings for the day that you choose, you will see **No readings to show...***

## Find a reading

Choose a date at the top of the screen. The list shows the last **14 days**. Older readings are not lost. You can still see them in the charts and in [Statistics](statistics.md), for as long as the app is set to keep them. See [Data Management](dataManagement.md).

Each line shows the value, the trend arrow and the time. You might also see these symbols:

- **A small dot beside the time:** the reading arrived late. For example, you left your iPhone at home and the sensor sent the missing readings when you came back.
- **An Apple Watch:** the reading came from your Apple Watch.
- **A dimmer Apple Watch:** both your iPhone and your Apple Watch received the same reading. See [Direct to Watch](../display/directToWatch.md).

## See the details

Select a reading to see everything that we know about it, such as:

- the device or service that it came from
- the time when it was measured, and when it arrived if it was late
- the value before and after calibration, adjustment and smoothing
- the change per minute.

This is very useful if you want to understand why xDrip4iOS shows a different value from another app. You will only see the information that your sensor or service gives us.

## Readings received after a gap

Some sensors save their readings when they can't reach your iPhone and send them later. For Dexcom, xDrip4iOS can recover up to 6 hours.

These readings fill the gap in your chart, but they do **not** raise alarms for something that happened in the past. If you were low during the gap, you will see it on the chart but you will not have been warned.

## Delete readings

You might want to delete a reading that is clearly false, such as a low caused by sleeping on your sensor.

- **One reading:** swipe it to the left and delete it.
- **Several readings:** select **Edit**, choose the readings and select the delete button.

If you use Nightscout, xDrip4iOS also asks Nightscout to delete them. If you share with Apple Health, the readings that xDrip4iOS wrote there are deleted too.

!!! warning
    You can't undo this. Your charts, statistics and reports will all change. If you are not sure, create a [backup](dataManagement.md) first.
