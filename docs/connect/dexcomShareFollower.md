# Dexcom Share follower

In this page, we will go through how to follow a person who uses the Dexcom app. The readings are downloaded from **Dexcom Share**, which is the Dexcom service for sharing readings.

## Before you configure it

Check these things first:

- The person who wears the sensor must use the official Dexcom app, or [send the readings from xDrip4iOS](../services/dexcomShare.md).
- **Share** must be enabled in the Dexcom app and there must be at least one follower invited. It can be any person. Without this, Dexcom does not share anything.
- You will need the username and password of **the person who wears the sensor**.

!!! important "Which account do I use?"
    You must log in with the Dexcom account of the person who **wears the sensor**. The account that you use in the Dexcom Follow app will **not** work here. This is the most common mistake.

As this is their personal account, please ask for their permission first.

The Dexcom ONE and ONE+ might not have the Share option. If you can't find it in the Dexcom app, use [Nightscout](nightscoutFollower.md) or a [Shared Calendar](sharedCalendar.md) instead.

## Configure

1. Open **Settings > Data Source**, select **Follower** and then `Dexcom Share`.
2. Select **Status**.
3. In **Account**, enter the username and password of the person who wears the sensor.
4. Select **Log In**.
5. Check that you are logged in under **Connection**.
6. Go to **Home** and check that there is a recent reading.
7. Check that **Keep-alive** is set to **Normal**. See [Background updates](follower.md#background-updates).

![Blank Dexcom Share follower settings](../img/screenshots/ios/dexcom-share-setup.png)

You don't have to choose the country. xDrip4iOS tries the Dexcom servers until it finds the correct one.

The username can be an e-mail address or a phone number. If you use a phone number, include the country code with the plus sign.

**Alias** is only a name that you will see in the app, so that you know who you are following. You can write whatever you like.

## How fast will I see the readings?

There is a new reading every **5 minutes**. xDrip4iOS checks once every minute if there is something new.

## If login or readings fail

| Problem | What to do |
| --- | --- |
| The login fails | Are you using the account of the person who wears the sensor? Try the same username and password in the Dexcom app or website. |
| The login worked before, but not now | Has the password been changed? xDrip4iOS stops trying after a wrong password, so that the account isn't blocked. Enter the new one. |
| You are logged in, but there are no readings | Check that Share is enabled in the Dexcom app and that there is at least one follower. |
| The readings are old | Check the phone of the other person. Does it have the internet? Does the Dexcom app have a recent reading? |

The **Service** section shows if Dexcom has a problem with its servers. When this happens, we can only wait.

See [Follower and service problems](../troubleshoot/follower.md) for more help.

## Share upload conflict

If you follow Dexcom Share, xDrip4iOS will switch off the option to upload to Dexcom Share. Otherwise, the app would send the same readings back again.
