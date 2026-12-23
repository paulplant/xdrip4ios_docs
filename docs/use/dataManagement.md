# Data Management

xDrip4iOS keeps your readings, treatments and settings **only on your iPhone**. We don't have a copy. In this page, we will go through how to save them, move them to another iPhone and delete them.

You will find everything in **Settings > Data Management**.

![Backup, import, and data-retention controls in Settings](../img/screenshots/ios/data-management-options.png)

!!! important
    If you lose your iPhone or you delete the app without a backup, **your data is gone** and nobody can recover it. Please create a backup from time to time, for example every month.

## Create Backup

1. Select **Create Backup**.
2. Choose what you want to include. If you are not sure, include everything.
3. Turn on **Encrypt Backup** and enter a password. We would recommend this.
4. Select **Create and Share Backup**.
5. Save the file somewhere **outside** of this iPhone, such as iCloud Drive or your computer.

![Backup contents before creating or sharing the file](../img/screenshots/ios/create-backup.png)

If you want to include your usernames and passwords, such as Nightscout or LibreLinkUp, enable **Backup Accounts**. This is only possible if the backup is encrypted.

![Encrypted backup options with the password fields left blank](../img/screenshots/ios/create-encrypted-backup.png)

!!! warning
    If you forget the password of the backup, **we can't recover it**.

### What is included?

| | Included? |
| --- | --- |
| Settings and alarms | Yes, if you select them |
| Glucose readings, calibrations and sensor history | Yes, if you select the readings |
| Treatments | Yes, if you select them |
| The history of your AID system | Yes, together with the readings or treatments |
| Usernames and passwords | Only with **Encrypt Backup** and **Backup Accounts** |
| The connection to your sensor | **No** |

## Restore Backup

1. Select **Restore Backup** and choose the file, which ends in `.xdripbackup`. You can also just open it from the Files app or an e-mail.
2. Enter the password if it has one.
3. Choose what to do with your history.
4. Choose which settings and accounts you want to restore.

| Option | What it does | When to use it |
| --- | --- | --- |
| **Keep Current Data** | Keeps what you have and adds what is missing | You are not sure. This is the safest one. |
| **Fill Gaps** | Only adds history where you don't have any | You lost some hours or days |
| **Replace Backup Range** | **Deletes** your history for those dates and uses the one in the backup | Your current history is wrong |
| **Ignore Data** | Doesn't restore any history | You only want the settings |

After this, check your units, your alarms and that there is a new reading.

### Move to a new iPhone

1. If you have a **Libre 3**, first copy the [Receiver ID](../connect/libre3.md#save-your-receiver-id) of the sensor. If you use a **Dexcom G7**, find the pairing code.
2. Create a backup on the old iPhone, with everything included and encrypted.
3. Install xDrip4iOS on the new iPhone and restore the backup.
4. On the **old** iPhone, disconnect the sensor in **Devices**. If you don't do this, both phones will try to use it.
5. On the **new** iPhone, add the sensor again in **Devices**. It will not be restarted.
6. Wait for a reading and test your alarms.
7. If you follow somebody with CareLink, you might need to log in again.

Don't delete the app from the old iPhone until everything is working.

## Import Data

If you use Nightscout, you can bring your history from there.

![Nightscout import message when no site URL is configured](../img/screenshots/ios/nightscout-import-not-configured.png)

1. Set up [Nightscout](../services/nightscout.md) first.
2. Select **Import Data > Nightscout**.
3. Choose what you want and for how many days.
4. Keep the app **open** until it finishes.

Nothing is duplicated and your current data is kept. If it stops in the middle, open the same screen to continue.

## Storage Info

Here you can see how many readings and treatments you have, and how much space they use. This is normally very small.

If you delete old data, the size might not change. This is normal because the app uses the same space again for the new readings.

## Manage Data

### Data Retention

The app deletes your oldest history automatically, so that it always runs quickly. By default, it keeps **90 days**.

![Automatic Housekeeping and the current history-retention period](../img/screenshots/ios/data-retention.png)

You can choose 7, 30, 90, 180 or 365 days. If you want to see your [Statistics](statistics.md) for a whole year, you need to choose 365 **before** the year begins, because deleted readings can't be recovered.

If you don't want it to delete anything, turn off **Automatic Housekeeping**.

This only affects your iPhone. Your data in Nightscout or Apple Health stays there.

### Data Deletion

You can also delete part of your history yourself, for example the readings of a bad sensor.

1. Create a backup first.
2. Select **Data Deletion**.
3. Choose what you want to delete and the dates.
4. Check the number of items.
5. Enter the six-digit code to confirm.

!!! warning
    **This can't be undone.** Check the dates twice.

If you only want to delete one or two readings, it's easier to do it in [Glucose Readings](glucoseReadings.md#delete-readings).
