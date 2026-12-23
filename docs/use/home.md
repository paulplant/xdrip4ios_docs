# Home

**Home** is the screen that you will use most. It shows your glucose, how it is changing and whether everything is connected correctly.

![Home before a CGM data source is connected](../img/screenshots/ios/home-no-cgm.png)

*This is what you will see before you connect a sensor or follow somebody. If this is your case, start with [First-time setup](../getting-started/firstSetup.md).*

## Is the glucose value recent?

The large number is your latest glucose value. Before you look at the number, **look at how many minutes old it is**.

- A new reading normally arrives every 5 minutes. Some sensors send one every minute.
- If there is no new reading for **more than 11 minutes**, the number turns grey, it is crossed out and the trend arrow disappears.

!!! warning
    Never use a grey, crossed out value to decide on insulin or treatment. It only tells you where your glucose **was**. Check it with a blood glucose meter.

Beside the value you will see:

- the **trend arrow**, which shows if your glucose is rising or falling, and how quickly
- the **change** since the previous reading. For example, `+5` means that it has gone up by 5.

The colour of the number depends on your [Glucose Ranges](glucoseRanges.md).

## Main chart

Each dot on the chart is a glucose reading. You can choose to see 3, 5, 8, 12 or 24 hours at the same time.

| To do this... | Do this... |
| --- | --- |
| See earlier readings | Drag the chart to the right |
| Return to now | Double-tap the chart |
| See fewer hours with more detail | Spread two fingers on the chart |
| See more hours | Pinch the chart |

When you drag the chart back in time, the large number **also** changes to show the value at that time. If you think that the value looks wrong, double-tap the chart to return to now.

Depending on your settings, the chart can also show your treatments, basal insulin, IOB, COB, calibrations and sensor noise. IOB means *insulin on board*, which is the insulin that is still working. COB means *carbs on board*, which are the carbs that you have not absorbed yet. You can choose what you want to see in [Home Screen](homeScreen.md).

## Mini chart

The small chart below shows the last 1, 2, 3 or 7 days. Double-tap it to change the number of days.

The highlighted part is what you can see in the main chart. Drag it to move quickly to another day.

## Show or hide therapy information

**Therapy** is one switch that shows or hides everything related to insulin and carbs: treatments, basal, IOB, COB, pump and AID information. An AID system is an app or pump that adjusts insulin automatically.

![Home with Therapy enabled, showing therapy details alongside glucose](../img/screenshots/ios/home-therapy-enabled.jpg)

*With **Therapy** enabled.*

![Home with Therapy disabled, showing glucose without therapy details](../img/screenshots/ios/home-therapy-disabled.jpg)

*With **Therapy** disabled.*

You can change it in [Quick Show/Hide](quickShowHide.md) or in **Settings > General > Home Screen**. This only changes what you see. Your treatments are **not** deleted.

!!! note "Example data"
    These values belong to one user. They are not a recommendation for your glucose or your treatment.

## Statistics

Below the charts, you can see how much time you were low, in range and high, together with:

- your average glucose
- **GMI**, which is an estimate of your HbA1c calculated from your sensor readings
- **CV**, which shows how much your glucose goes up and down. A lower number means that it is more stable.

Use the menu to choose today, 1 day, 7 days, 30 days or 90 days. If you have only just started to use the app, the longer periods will only contain the days that you have.

Open [Statistics](statistics.md) if you want more detail or a PDF report for your doctor.

## Landscape chart

Turn your iPhone sideways to see one complete day. If nothing happens, enable **Chart Rotation** in [Quick Show/Hide](quickShowHide.md) and check that the rotation lock of your iPhone is off.

- Swipe left or right, or use the arrows, to change the day.
- Double-tap the date to return to today.
- Double-tap the range summary to change between **Time in Range** and **Time in Tight Range**. The first one is 70 to 180 mg/dL (3.9 to 10.0 mmol/L) and the second one is 70 to 140 mg/dL (3.9 to 7.8 mmol/L).

You can also compare the day with your usual pattern. This is called an AGP (Ambulatory Glucose Profile) and it shows what your glucose normally does at each time of the day. Use **Show AGP chart data** to choose if it uses the last 3, 7, 30, 60 or 90 days, or select **None** to hide it.

## Sensor and connection

Near the bottom of **Home** you will find:

- a **progress line** that shows how much of the sensor life has been used. You can choose **Elapsed** or **Remaining** in **Settings > General > Home Screen > Sensor Lifetime**.
- the **data source**, which is your transmitter or the service that you are following. It also tells you if there is a problem with the connection.
- a coloured **sensor noise** indicator, if your sensor gives us this information.

Double-tap the data source to go directly to its settings.

Sensor noise tells you if the signal is jumping around. It does **not** tell you if the value is accurate. If a value doesn't match how you feel, check it with a blood glucose meter.

If xDrip4iOS detects a problem with your sensor, you will see a warning at the top of the screen. Select it to see more information. See [Sensor health warnings](alertsAndNotifications.md#sensor-health-warnings).

## Pump and AID information

If you use CareLink, or your AID system sends its information to Nightscout, you will also see your pump and loop status here. Select it to open all of the details.

- When you move the chart into the past, this information changes to match that time and looks faded.
- CareLink sends IOB but it does not send COB. xDrip4iOS can estimate your COB if you record your carbs. See [Treatments settings](treatmentSettings.md).

xDrip4iOS only **shows** this information. It does **not** control your pump and it never delivers insulin.

## Home toolbar

The buttons at the top of **Home** open these screens:

| Button | What you can do |
| --- | --- |
| [Snooze](snooze.md) | Silence your alarms for a while |
| [Glucose Readings](glucoseReadings.md) | See or delete individual readings |
| [Sensor](sensor.md) | Start, stop or calibrate your sensor |
| [Glucose Adjustments](glucoseAdjustments.md) | Correct or smooth your readings |
| [Quick Show/Hide](quickShowHide.md) | Change what you see on **Home** |
| [Screen Lock](screenLock.md) | Keep the screen on |

You might not see all of them. For example, a follower can't start or calibrate a sensor.

If you use [Glucose Adjustments](glucoseAdjustments.md), press and hold its button to see your original readings. Release it to go back.

## iPad

The iPad uses the extra space to show more information at the same time. See [iPad use](ipad.md).

## If something is missing

- **No value, or an old one:** go to [No readings or disconnections](../troubleshoot/connectionProblems.md).
- **No treatments, IOB or COB:** check that **Therapy** is enabled in [Quick Show/Hide](quickShowHide.md).
- **No sensor information:** some services do not send it to followers.
