# First-time setup

In this page, we will go through the basic setup, so that you finish with a recent glucose value on **Home** and alarms that you can trust.

## Select the glucose unit

Open **Settings > General** and choose `mg/dL` or `mmol/L`. Use the same unit as your blood glucose meter and your doctor.

Do this first. All of the values in your ranges and alarms use this unit.

If you are not sure, a normal value looks like **100** in mg/dL and like **5.6** in mmol/L.

## Select Master or Follower

Open **Settings > Data Source**.

- Choose **Master** if this iPhone will connect to **your own sensor**.
- Choose **Follower** if this iPhone will show the readings of **another person** or of a service on the internet.

![Settings with the Master or Follower choice open](../img/screenshots/ios/master-follower-choice.png)

If you are not sure, read [Choose a data source](dataSource.md).

!!! warning
    If you are already using a sensor as a **Master** and you change to **Follower**, xDrip4iOS will stop that sensor and disconnect it. The app will ask you to confirm first.

## Configure the source

- If you chose **Master**, continue with [Add a direct CGM device](../connect/cgm.md).
- If you chose **Follower**, continue with [Follower mode](../connect/follower.md).

Come back here when you have finished.

## Confirm the first reading

Go to **Home** and check three things:

1. Is there a glucose value?
2. Is it only a few minutes old?
3. Does it make sense? Compare it with a blood glucose meter.

If **yes**, then let's continue.

If **not**, wait for 10 to 15 minutes with the iPhone close to the sensor. A new sensor also needs to warm up before it gives any values. This takes from 30 minutes to 2 hours depending on the type.

Do **not** delete the sensor and add it again every few minutes. This normally makes it take longer. If there is still nothing after 15 minutes, go to [No readings or disconnections](../troubleshoot/connectionProblems.md).

!!! note
    A sensor value and a blood glucose meter will almost never be exactly the same, because they do not measure the same thing. The sensor measures the fluid under your skin, which is several minutes behind your blood when your glucose is rising or falling quickly.

## Configure safety-related options

Now that you have readings, please spend a few minutes on these. Don't skip them.

1. **Alarms.** Open [Alerts and Notifications](../use/alertsAndNotifications.md) and check the values. Very Low, Low, High and Very High are already enabled, but you might want different values.
2. **Sound.** By default, your iPhone in silent mode will also silence the alarms. If you need to wake up, follow [Hear your alarms during the night](../use/alertsAndNotifications.md#hear-your-alarms-during-the-night).
3. **Glucose Ranges.** Choose the [colours and lines](../use/glucoseRanges.md) for your chart. These are separate from your alarms.
4. **Keep-alive.** If you are a follower, check that this is **not** set to **Disabled**. See [Background updates](../connect/follower.md#background-updates).

And one more thing. **Never** force-close xDrip4iOS by swiping it away. It can't warn you if it isn't running.

## Create a backup

Open **Settings**, scroll to **Data Management** and select **Create Backup**. If you lose or change your iPhone, this will save you a lot of time.

Some information about a connected sensor can't be included in a backup. Read [Restore Backup](../use/dataManagement.md#restore-backup) before you move to another iPhone.

## What's next?

These are all optional:

- [Apple Watch](../display/appleWatch.md)
- [Widgets and Live Activities](../display/widgetsLiveActivities.md)
- [Nightscout](../services/nightscout.md)
- [Apple Health](../services/appleHealth.md)
- [Treatments](../use/treatments.md), if you want to record your insulin and carbs.
