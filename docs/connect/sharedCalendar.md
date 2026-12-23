# Shared Calendar follower

This is a simple way to follow somebody **without any extra account or website**. It only uses the calendar of your iPhone.

## How does it work?

The person with the sensor uses xDrip4iOS as a **Master**. Their app writes each new reading into a calendar. They share this calendar with you, and your xDrip4iOS reads it.

We would recommend an **iCloud** calendar, because it is very reliable for this.

It works between all of the releases of the app, including xDrip4iOS and Zukka. The two phones don't need to have the same one.

!!! note "Is it right for me?"
    It's a great option for a family where everybody has an iPhone and you only want to see the glucose. If you also want to see treatments or the status of a pump, use [Nightscout](nightscoutFollower.md).

## On the iPhone with the sensor

1. Set up [Calendar Share](../services/calendarShare.md). Create a **new** calendar just for this.
2. Share this calendar with the other person from Apple's Calendar app.

## On your iPhone

First, accept the invitation to the calendar and check that you can see it in Apple's Calendar app. If **not**, xDrip4iOS will not see it either.

Then:

1. Open **Settings > Data Source**, select **Follower** and then `Shared Calendar`.
2. Select **Status**.
3. If iOS asks you, allow **Full Access** to your calendars.
4. In **Calendar To Use**, choose the calendar that was shared with you.
5. Go to **Home** and wait for a reading.
6. Check that **Keep-alive** is set to **Normal**. See [Background updates](follower.md#background-updates).

![Shared Calendar in the Follower data-source list](../img/screenshots/ios/follower-service-choices.png)

The name of the person comes from the alias that was entered on the other iPhone.

## How fast will I see the readings?

Normally in a couple of minutes, but it depends on Apple. iOS decides when it updates the calendars, so sometimes it can take longer. We can't change this.

The other person can choose to include the recent history. If they do, short gaps in your chart will be filled.

## If readings do not appear

Check these things in order:

1. Does the **other** iPhone have a recent reading in xDrip4iOS?
2. Is **Calendar Share** enabled there?
3. Do both iPhones have the internet?
4. Open Apple's Calendar app on **your** iPhone. Can you see the reading there? If **not**, the problem is in the calendar and not in xDrip4iOS. Check that it is still shared.
5. Have you chosen the correct calendar in xDrip4iOS?
6. Does xDrip4iOS have **Full Access** to your calendars?
7. Is **Keep-alive** enabled?

See [Follower and service problems](../troubleshoot/follower.md) for more help.
