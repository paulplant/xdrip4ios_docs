# Advanced Settings

**Most people never need to open this section.** These options are for very specific situations, or for when we ask you to change something to find a problem.

If you are not sure what an option does, please leave it as it is. If you change one, write down the old value first.

## See the options

Open **Settings > Advanced Settings** and enable **Show Advanced**. They will be hidden again after a short time, but your changes are kept.

![Advanced options shown in Settings](../img/screenshots/ios/advanced-settings-options.png)

*The values in this picture are only an example. Don't copy them.*

## Options that you might want to use

| Option | What it does | Default advice |
| --- | --- | --- |
| **Translate Documentation** | Opens this guide in the language of your app | Leave it on. Turn it off if you prefer to read it in English. |
| **StandBy Big Numbers** | Shows the glucose as large as possible in [StandBy](../display/widgetsLiveActivities.md#standby) | Turn it on if you use your iPhone as a clock at night |
| **StandBy Night Mode** | Allows a version with high contrast in the dark | The same |
| **Frequent Nightscout Uploads** | Sends all of the readings to Nightscout, instead of one every 5 minutes | Leave it off |
| **Frequent HealthKit Writes** | The same, for Apple Health | Leave it off |
| **CAGE Max Hours** | How many hours you can use a cannula before it is shown as old. Enter `0` to go back to the default of 72 hours. | Change it if you use yours for longer |

*CAGE* is the age of the cannula, which is the small tube of your insulin pump.

The two **Frequent** options only make a difference with a sensor that sends a reading every minute. They use more space and more battery.

## Options for when we ask you to change them

| Option | What it is for |
| --- | --- |
| **Libre 2 Gen 2 Credentials** | The file that is needed to connect to these sensors. See [Gen 2 credentials](../connect/libre2.md#gen-2-credentials). |
| **Libre 3 Credentials** | The file that is needed to connect to a Libre 3. See [Libre 3 credentials](../connect/libre3.md#libre-3-credentials). |
| **Fallback Download URL** | Another address to download these files from |
| **Suppress Unlock Payload** | Only for a very special setup with another app and a Libre 2. If you turn it on by mistake, your Libre 2 can stop working. |
| **LibreLinkUp version** | The version that the app uses to talk to LibreLinkUp. A wrong value can block your account. |
| **CareLink version** | The same, for CareLink. A wrong value stops the readings. |
| **NSLog** and **OSLog** | Technical information for developers. Leave them off. |

## Share Issue Report

This creates a report with a lot of technical information for the developers. It can include private data, so only send it if a developer asks you to. See [Detailed Issue Reports](../troubleshoot/reportingIssues.md#detailed-issue-reports).

Leave **Use Debug Level** off unless we ask you to turn it on.

For normal problems, use the [Activity Log](../troubleshoot/activityLog.md) instead.
