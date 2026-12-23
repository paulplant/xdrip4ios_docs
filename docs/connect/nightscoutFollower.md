# Nightscout follower

In this page, we will go through how to follow a person who has a **Nightscout** site. This is the most complete way to follow somebody, because you can also see their treatments and the status of their Loop, Trio, iAPS or AAPS system.

Nightscout is a personal website that stores the glucose readings of one person. If the person that you follow doesn't have one, it could be easier to use another [follower source](follower.md).

## What you need

Ask the person who looks after the site for:

- The **address** of the site. It must start with `https://`.
- A **token** with permission to read. If you also want to add treatments from your phone, it needs permission to write them.

!!! tip "Use a token and not the API secret"
    The **API secret** is the main password of the site. Anybody who has it can change everything. A **token** only gives the permission that you need and it can be removed later. You can create one in the **Admin Tools** of the Nightscout site.

## Configure

1. Open **Settings > Data Source**, select **Follower** and then `Nightscout`.
2. Open **Settings > Sharing and Services > Nightscout**.
3. Enter the address of the site and the token.
4. Select **Test Connection**. If it fails, check the address and the token.
5. Go to **Home** and check that there is a recent reading.
6. Check that **Keep-alive** is set to **Normal**. See [Background updates](follower.md#background-updates).

![Nightscout site and authentication settings](../img/screenshots/ios/nightscout-settings.png)

You can see the status of the connection in **Settings > Data Source > Status**.

![Nightscout follower status before a site is configured](../img/screenshots/ios/nightscout-follower-status.png)

*In this example, there is no site yet, so it says **Not Configured**.*

**Alias** is only a name that you will see in the app, so that you know who you are following.

!!! note
    A good connection only means that the site is working. It doesn't mean that it has new readings, so always check the time of the last one.

## AID Type

An **AID** system controls an insulin pump automatically. If the person that you follow uses one, you can also see its status.

Open **Settings > Sharing and Services > Nightscout > AID Type**:

| They use... | Select |
| --- | --- |
| Loop | **Loop** |
| Trio, iAPS, AAPS or OpenAPS | **OpenAPS/Trio/iAPS/AAPS** |
| None of these | **None** |

This only changes what you **see**. You can't control the pump of the other person from xDrip4iOS.

If you choose the correct system, you can also enable the [Not Looping](../use/alertsAndNotifications.md) alarm. It will warn you if the system has stopped working.

## Reading history and gap filling

If your iPhone was switched off or without the internet, xDrip4iOS will fill the gap when you open the app again, if the readings are in Nightscout. The same is done for the treatments.

You will **not** get an alarm for these old readings.

## If it does not connect

- Does the address start with `https://`?
- Can you open the same address in Safari?
- Is the token correct? Copy and paste it instead of typing it.
- Does the site use a special port? If you don't know what this is, then it probably doesn't.

If it connects, but the readings are old, open the site in Safari. If they are also old there, the phone of the other person isn't sending them.

See [Follower and service problems](../troubleshoot/follower.md) for more help.

## Do not upload readings back to the same site

If you follow a Nightscout site, don't send the readings back to it. It would create duplicates.
