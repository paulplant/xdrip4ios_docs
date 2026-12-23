# LibreLinkUp follower

In this page, we will go through how to follow a person who uses the Libre app. The readings are downloaded from **LibreLinkUp**, which is the Abbott service for sharing readings.

## Before you configure it

You need to do this once with the official apps:

1. In the **Libre app** of the person who wears the sensor, open the option to share with **LibreLinkUp** and invite **your** e-mail address.
2. Install the **LibreLinkUp** app on your iPhone and create your own account with the same e-mail address.
3. Accept the invitation.
4. Check that you can see the readings in the LibreLinkUp app.

**Can you see the values there?** If **not**, xDrip4iOS will not be able to see them either, so fix this first. If **yes**, then let's continue.

!!! important "Which account do I use?"
    Use your **LibreLinkUp** account. It's the one that was invited. Don't use the Libre account of the person who wears the sensor.

!!! note "Do you want to follow yourself?"
    It's also possible. You can invite another e-mail address of your own. This is a good option if you want to keep using the Libre app and also have xDrip4iOS.

## Configure

1. Open **Settings > Data Source**, select **Follower** and then `LibreLinkUp`. If the account is from the separate Russian service, select `LibreLinkUp Russia`.
2. Select **Status**.
3. In **Account**, enter the e-mail address and password.
4. Select **Log In**.
5. Check that you are logged in under **Connection**.
6. Go to **Home** and check that there is a recent reading.
7. Check that **Keep-alive** is set to **Normal**. See [Background updates](follower.md#background-updates).

![Blank LibreLinkUp follower settings](../img/screenshots/ios/librelinkup-setup.png)

You don't have to choose the country because the app will find it.

**Alias** is only a name that you will see in the app. You can write whatever you like.

## How fast will I see the readings?

xDrip4iOS checks once every **minute**. The phone of the other person needs the internet and must be close to the sensor.

## 15-day Libre Plus sensors

LibreLinkUp doesn't always tell us exactly which sensor is being used. If the person wears a **Plus** sensor, which lasts for 15 days, enable **Is a Libre Plus?** in the **Sensor** section.

This only corrects the end date that you see in xDrip4iOS. It doesn't change the sensor.

If you use Nightscout and **Upload Sensor Start Time** is enabled, the start of the sensor can also be sent there.

## Login protection

If the password is wrong, xDrip4iOS stops trying. This is to protect you, because Abbott can block an account after too many attempts.

Enter the correct password and select **Log In** again.

## If login or readings fail

| Problem | What to do |
| --- | --- |
| The login fails | Try the same e-mail and password in the LibreLinkUp app. |
| The login worked before, but not now | Open the LibreLinkUp app. Abbott might be asking you to accept new terms of use. Accept them and log in again in xDrip4iOS. |
| You are logged in, but there are no readings | Check that you have accepted the invitation and that you can see the values in the LibreLinkUp app. |
| The readings are old | Check the phone of the other person. Does the Libre app have a recent reading? Does it have the internet? |

The **Service** section shows if Abbott has a problem with its servers.

See [Follower and service problems](../troubleshoot/follower.md) for more help.

!!! warning
    If the person who wears the sensor connects it **directly** to xDrip4iOS, the Libre app stops receiving readings and LibreLinkUp will not work. In this case, use [Nightscout](nightscoutFollower.md) or a [Shared Calendar](sharedCalendar.md) instead.
