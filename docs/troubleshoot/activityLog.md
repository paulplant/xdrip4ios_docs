# Activity Log

The Activity Log is like a diary of the app. It tells you what has happened in the last **24 hours** in normal words, so that you can understand it without being a developer.

Open **Settings > Troubleshooting > Activity Log**. The newest information is at the top.

![Activity Log filtered to show app starts](../img/screenshots/ios/activity-log-filtered.png)

## What can I find there?

- when the app was started or closed
- when your sensor connected and disconnected
- each reading that arrived
- the alarms that sounded, and if they were snoozed
- problems with an account or with a service such as Nightscout, and when they were solved
- changes to your settings
- calibrations and new sensors.

It doesn't show everything. For example, it doesn't repeat things that are working well. If there is nothing for some time, it doesn't always mean that the app was stopped.

If you see `orig` next to a reading, it is the original value before [Glucose Adjustments](../use/glucoseAdjustments.md).

## How to use it

Let's imagine that you didn't receive an alarm at 3 in the morning:

1. Open the Activity Log.
2. Look for the entries around 03:00.
3. Were there any readings? If **not**, the app had no data. Look for a disconnection just before.
4. If there were readings, did the alarm start? If it says that it was **snoozed**, you have found the reason.

Use the search field to find a word, for example the name of your sensor. Clear it to see everything again.

!!! important
    Open it on the **same day**. After 24 hours, the information is deleted.

The time on the left is when the app wrote the entry. A reading can have an older time if it was recovered after a gap.

## Copy or share the log

Use the buttons at the top to copy it or send it to the person who is helping you. The app never sends it by itself.

Even if you have searched for something, the **complete** log is copied. It also includes your version, your type of iPhone, your sensor and the main settings. This is exactly what we need to help you.

!!! warning
    The log doesn't include your passwords, account names or the address of your Nightscout site. But it **does** have your glucose values and the times, so have a look at it before you post it in a public place.

## Activity Log and Issue Report are different

| | Activity Log | Issue Report |
| --- | --- | --- |
| Who is it for? | You and the people who help you | Only the developers |
| Private information | Your glucose and the times | Much more |
| When to send it | When you ask for help | Only if a developer asks you |

See [How to ask for help](reportingIssues.md).
