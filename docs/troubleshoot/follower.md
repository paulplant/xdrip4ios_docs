# Follower and service problems

Use this page if you **follow** another person and the readings are old or missing.

## Find out where the problem is

Each reading has to go through three steps:

1. From the **sensor** to the phone of the other person.
2. From that **phone** to the service on the internet, for example Nightscout or LibreLinkUp.
3. From the **service** to your xDrip4iOS.

If you know which step is failing, you have already done half of the work. Open the official app or the website of the service. **Is there a recent reading?**

- If **not**, the problem is in step 1 or 2. You can't fix it on your iPhone. Call the other person and ask them to check their phone.
- If **yes**, the problem is on your iPhone. Continue here.

!!! tip
    What to ask the other person: "Do you see your glucose on your phone? Do you have the internet? Has your phone run out of battery?"

## It only updates when I open the app

This is the most common problem. The account is working, but iOS is putting the app to sleep.

1. Open **Settings > Data Source > Keep-alive**.
2. If it is **Disabled**, change it to **Normal**.
3. If it is already **Normal**, try **Aggressive**.
4. Check that you don't **force-close** the app.
5. After you restart your iPhone, open xDrip4iOS once.

![Keep-alive choices for Follower mode](../img/screenshots/ios/follower-keep-alive-options.png)

See [Background updates](../connect/follower.md#background-updates) for all of the details.

## There are no readings, even with the app open

1. Is **Follower** selected in **Settings > Data Source**, with the correct service?
2. Do you have the internet? Open any website to check it.
3. Select **Status**. Are you logged in? Is there an error?
4. If the login has failed, check the username and password. The app **stops trying** after a wrong password, so you must enter it again.

![Follower mode, keep-alive, and selected data source](../img/screenshots/ios/follower-mode-settings.png)

!!! note
    You can be **logged in** and still have old readings. A good connection only means that the service has answered. Always look at the time of the reading.

## Check your service

### Nightscout

- Can you open the site in Safari? If **not**, the site itself has a problem.
- Does the address start with `https://`?
- Is the token still valid?
- Don't send the readings back to the same site.

More information in [Nightscout follower](../connect/nightscoutFollower.md#if-it-does-not-connect).

### LibreLinkUp

- Use your **LibreLinkUp** account and not the Libre account of the other person.
- Open the LibreLinkUp app. You might have to accept new terms of use.
- Has the other person connected their sensor **directly** to xDrip4iOS? Then LibreLinkUp doesn't receive anything.

More information in [LibreLinkUp follower](../connect/libreLinkUp.md#if-login-or-readings-fail).

### Dexcom Share

- Use the account of the person who **wears the sensor**. Your own Dexcom Follow account will not work.
- Is **Share** enabled in their Dexcom app, with at least one follower?

More information in [Dexcom Share follower](../connect/dexcomShareFollower.md#if-login-or-readings-fail).

### CareLink

- Is the region correct?
- Is the same Care Partner account used on another phone or app? Create one that is only for xDrip4iOS.
- Has Medtronic asked you to log in again? Open **Status** and check.
- If you see the glucose but not the pump, check that **Pump & Treatments** is set to **Automatic**.

More information in [CareLink follower](../connect/careLink.md#if-carelink-does-not-connect).

### Shared Calendar

- Can you see the reading in Apple's Calendar app on **your** iPhone? If **not**, the calendar isn't being shared correctly.
- Does xDrip4iOS have **Full Access** to your calendars?

More information in [Shared Calendar follower](../connect/sharedCalendar.md#if-readings-do-not-appear).

### Medtrum EasyView

- If you use a care-giver account, is the correct person selected?

More information in [Medtrum EasyView follower](../connect/medtrumEasyView.md#if-login-or-readings-fail).

## It stopped working for everybody

Sometimes a company changes something in its servers and the readings stop for all of the users of that service. Look at the **Service** section in **Status**, and check in the [support group](reportingIssues.md#where-to-ask) if other people have the same problem. If this happens, you will probably need to [update the app](../install/update.md).

## Make sure that you find out

You don't want to discover in the morning that there were no readings during the night. Check that the [Missed Readings](../use/alertsAndNotifications.md) alarm is enabled. It will warn you when the readings stop.
