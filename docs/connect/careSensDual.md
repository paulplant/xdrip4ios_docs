# CareSens Dual

The **CareSens Dual** is a meter that measures blood glucose and blood ketones. You can connect it to xDrip4iOS by Bluetooth to import your results.

This does not replace your sensor. The value on **Home** still comes from your sensor or from the service that you follow.

## Pair the meter

You only have to do this once. The buttons on the meter are a little complicated, so go slowly.

**On the meter:**

1. Hold **S** until you see `SET`.
2. Press the **right arrow** until you see `YES`, then press **S**.
3. When you see `BT`, press the **right arrow** until you see `PAIR`, then press **S**.
4. The meter will show a PIN.

**On the iPhone:**

1. Open **Devices > + > Glucose Meters > CareSens Dual**.
2. Select **Scan for Meter**.
3. Select your meter. If there is more than one, select **Scan Meter Label** and scan the square code on the back of your meter.
4. When iOS asks you, enter the PIN.

!!! tip
    Check the date and time of the meter before you import anything. xDrip4iOS uses the time of the meter, so if it is wrong, the results will be in the wrong place.

## Import readings

The first time, you will see **Review Meter History** with the results that are already in the meter. Select the ones that you want to keep and then **Import**. If you don't want any of them, select **Skip Existing Readings**.

After that, it is automatic. Keep xDrip4iOS **open** on the screen, do your test and take out the strip. The result is sent straight away.

If the app wasn't open, you can do it later:

1. Open the meter in **Devices** and select **Sync Now**.
2. Hold the **right arrow** on the meter until you see `bT SEnd`.

## Where can I see the results?

Open **Treatments**. Your blood glucose is shown as **Blood Glucose Check** and your ketones as **Ketones**.

The ketones are **not** sent to Nightscout. They stay on your iPhone.

Importing a blood glucose check does **not** calibrate your sensor.

!!! warning
    If you have high ketones, follow the plan of your diabetes team. xDrip4iOS only stores the value and it will not give you an alarm.

## If a reading is missing

- Is Bluetooth switched on and allowed for xDrip4iOS?
- Is the meter close to the iPhone?
- Is there a message about the clock of the meter in the device screen?
- Look at **Last Sync** and try **Sync Now** again.

If you remove the meter from **Devices**, the results that you have already imported stay in **Treatments**.
