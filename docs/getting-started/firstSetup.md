# First-time setup

Finish the basic setup before adding widgets, a Watch, or sharing services. The first goal is a **Home** reading with a current timestamp. A connected account or Bluetooth device alone does not confirm that fresh glucose is arriving.

## Select the glucose unit

Under **Settings > General**, select the glucose unit used by you and your care team. Do this before configuring ranges or alerts.

## Select Master or Follower

Open **Settings** and choose one mode:

- **Master** connects to supported CGM hardware through the **Devices** tab.
- **Follower** receives readings from an online account, Nightscout site, or shared calendar.

Changing from Master to Follower removes the active direct CGM and ends its sensor session in xDrip4iOS. The app asks for confirmation when required. Dexcom Share upload is also disabled if it would conflict with Dexcom Share follower mode.

![Settings with the Master or Follower choice open](../img/screenshots/ios/master-follower-choice.png)

*Choose Master when this iPhone connects to a CGM. Choose Follower when it receives readings from another source.*

## Configure the source

For Master mode, continue with [Add a direct CGM device](../connect/cgm.md).

For Follower mode, select the required service from **Data Source**, then select **Status** to configure it. Continue with the [Follower overview](../connect/follower.md).

!!! tip
    If you are unsure which mode to choose, ask where this iPhone will get its *first* glucose reading. Use **Master** for its own supported CGM connection and **Follower** for an online or shared source. You can add optional uploads after the reading works.

## Confirm the first reading

Return to **Home** and confirm that:

- The glucose value is plausible.
- The reading timestamp is current.
- The data source section at the bottom of the **Home** screen does not show an error.

Wait for the normal reading interval of your system. Do not repeatedly delete and add a device while it is connecting.

If the timestamp remains old, check the selected source's **Status** or the device's connection state before changing alarms or display options. Follow [No readings or disconnections](../troubleshoot/connectionProblems.md) for the next checks.

## Configure safety-related options

Review these settings:

- glucose ranges
- Alarm Types and alarm schedules
- notification display
- **Keep-alive** under **Settings > Data Source**, if you use Follower mode
- any Nightscout, Dexcom Share, Apple Health, or AID integration.

Test alert sounds at a safe time. iOS volume, Focus modes, notification permission, and the mute switch can affect what you hear.

After setup is complete, open **Settings**, scroll to **Data Management**, and select **Create Backup**.

!!! info
    A backup protects settings and stored history, but some active sensor connection details need to be entered again on another device. Read [Data Management](../use/dataManagement.md#restore-backup) before moving an active sensor.
