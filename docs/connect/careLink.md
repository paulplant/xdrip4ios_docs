# CareLink follower

In this page, we will go through how to see the readings of a Medtronic system in xDrip4iOS. They are downloaded from CareLink, which is the Medtronic website.

You can use it to follow another person, or to see your own Medtronic readings. xDrip4iOS can't connect directly to a Medtronic sensor or pump.

## Before you configure it

Check these things first:

- Is the Medtronic app of the person with the pump or sensor sending the readings to CareLink? If you are using the CareLink Connect app, **can you see the values?** If **not**, fix this first.
- Do you have a **Care Partner** account that can see that person?
- Is the account from the **United States** or from another country?

!!! important "Use a separate account"
    We would recommend that you create a Care Partner account that you **only** use for xDrip4iOS. If you use the same account in another app or on another phone, Medtronic can close one of the two sessions. You would keep being logged out.

## Configure

1. Open **Settings > Data Source**, select **Follower** and then `CareLink`.
2. Select **Status**.
3. In **Account**, choose the correct region.
4. Select **Log In**. The Medtronic login page will open.
5. Enter your username and password and follow the steps.
6. If the account can see more than one person, choose the correct one in **Profile**.
7. Go to **Home** and check that there is a recent reading.
8. Check that **Keep-alive** is set to **Normal**. See [Background updates](follower.md#background-updates).

![CareLink account setup in xDrip4iOS](../img/screenshots/ios/carelink-account-setup.png)

You don't have to write your username and password in xDrip4iOS. If you do, they are only used to fill in the Medtronic page for you.

xDrip4iOS will keep you logged in for as long as it can, but Medtronic can ask you to log in again at any time. This is another good reason to have a [Missed Readings](../use/alertsAndNotifications.md) alarm.

## How fast will I see the readings?

There is a new reading every **5 minutes**, but it has to go from the pump to the phone, then to Medtronic and then to you. Expect it to be a few minutes old when you see it.

## Pump and treatment information

If CareLink has information about the pump, you can see it on **Home**. Select it to see all of the details. Depending on the system, you will see:

- active insulin
- basal insulin
- insulin left in the reservoir
- the battery of the pump
- when the pump was last connected
- if **SmartGuard** is active.

xDrip4iOS **only shows** this information. It can't control the pump.

You can also use accounts without a pump. For example, with an InPen you can see the active insulin.

If you only want to see the glucose, set **Pump & Treatments** to **None** in **Settings > Data Source**.

!!! note "Carbs on board"
    CareLink does not provide this value. If the carbs are recorded as treatments, xDrip4iOS can calculate an estimate. See [Treatment settings](../use/treatmentSettings.md).

## Automatic basal on the chart

When the pump gives basal insulin automatically, you can choose how to show it in **Therapy Display > Automatic Basal**:

- **Basal Pulses** shows each small dose as it was given.
- **Temp Basals** shows it as a rate in units per hour.

It's only a different way of drawing the same insulin.

## Statistics and reports

If there is enough history, you will also see the average insulin per day and the average carbs in [Statistics](../use/statistics.md). The PDF report has a CareLink or SmartGuard section.

The report will not show a curve for carbs on board or the programmed basal profile, because CareLink does not provide them.

## If CareLink does not connect

| Problem | What to do |
| --- | --- |
| You can't log in | Check the region first. Then try the same username and password on the CareLink website. |
| You are logged out again and again | Is the same account being used in another app or phone? Create a separate one for xDrip4iOS. |
| You are connected, but there are no readings | Check that the correct person is selected in **Profile**. |
| The readings are old | Check the CareLink Connect app. If they are also old there, the phone of the other person isn't sending them. |
| It suddenly stopped working for everybody | Medtronic could have changed something. Check that you have the latest version of xDrip4iOS and ask in the support group. |

There is also a CareLink version number in **Advanced Settings**. Only change it if we ask you to, because an incorrect number will stop the downloads.

See [Follower and service problems](../troubleshoot/follower.md) for more help.
