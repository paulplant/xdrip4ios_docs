# Glucose Adjustments

Sometimes a sensor is always a little too high or too low, and it doesn't allow you to calibrate it. With **Glucose Adjustments**, you can correct the values that you see in xDrip4iOS. You can also make the chart smoother.

Your original readings are always kept, so you can go back at any time.

Select **Glucose Adjustments** at the top of **Home** to open it.

!!! danger "Please be careful"
    When you adjust the values, you are also changing **your alarms**. If you add 20 mg/dL to every reading, your Low alarm will sound later than before. If your adjusted values go to Loop, iAPS or Trio, they are used to **give you insulin**.

    Only do this with good results from a blood glucose meter. If your sensor is very wrong, change it instead.

## Do I need this?

| Your situation | What to do |
| --- | --- |
| The sensor is close to your meter, sometimes higher and sometimes lower | **Nothing.** This is normal. |
| It is the first day of the sensor | **Wait.** It normally gets better. |
| Your sensor allows you to calibrate | [Calibrate](sensor.md#when-calibration-is-available) instead |
| It is **always** higher or lower by a similar amount | Use an **Offset** |
| It is correct in range, but wrong when you are high or low | Use a **Curve** |
| The value is right, but the line jumps up and down | Use **smoothing** |
| It is different by more than 50 mg/dL | The app doesn't allow it. **Change the sensor.** |

If you already use a calibration, the offset and the curve are not available. This is so that you don't correct the same values twice.

!!! note "The values will be different in your other apps"
    If you are a follower, or if you use a Dexcom in **Coexistence Mode**, the other app will still show the original value. This is normal.

## Before you start: add your blood glucose checks

You need real values to compare with. Don't change the curve just because it looks nicer!

1. Wash and dry your hands and check your glucose when it is **stable**.
2. Open **Treatments**, select **+** and then **Blood Glucose Check**.
3. Enter the value and the time.
4. Do this several times during one or two days, with your glucose at different levels.

You need at least **one** check for an offset, and at least **two** for a curve. More is better.

These checks are shown as points on the chart in **Glucose Adjustments**. If you can't see them, increase **Preview Hours**.

## Offset

An **offset** adds or subtracts the same amount from all of the values.

For example, if your meter says 110, 160 and 210 and your sensor says 100, 150 and 200, an offset of **+10 mg/dL** fixes all of them.

1. Open **Offset & Curve** and select **Offset** in **Mode**.
2. Use the plus and minus buttons until the line goes through your blood glucose checks. You can also select the glucose value and enter the result of your meter. The app will then calculate the offset for you.

If the offset is more than **30 mg/dL** (1.7 mmol/L), the app will warn you. The maximum is **50 mg/dL** (2.8 mmol/L).

Most people only need this. If the line now goes through your checks, you have finished.

## Curve

Some sensors are correct in the middle, but the highs are not high enough and the lows are not low enough. Others do the opposite. An offset can't fix this, but a **curve** can.

### Scale

- **1.00** doesn't change anything.
- **More than 1.00** makes the highs higher and the lows lower.
- **Less than 1.00** makes the highs lower and the lows higher.

This is what happens in the **Normal** shape without an offset:

| Original value | Scale 0.90 | Scale 1.10 |
| ---: | ---: | ---: |
| 70 mg/dL | 73 mg/dL | 67 mg/dL |
| 100 mg/dL | 100 mg/dL | 100 mg/dL |
| 200 mg/dL | 190 mg/dL | 210 mg/dL |

### Shape

This decides which part is changed the most: **Normal**, **Highs** or **Lows**. It does nothing if the scale is 1.00.

### How to do it

1. Start with the **Offset** until the values in range are correct.
2. Change **Mode** to **Both**.
3. Look at your high and low checks and change the **Scale** little by little.
4. If only the highs or only the lows are wrong, change the **Shape**.

It takes a little practice, but you can see the result on the chart before you apply it.

## Smoothing

Smoothing removes the small jumps in the line. It does **not** make the sensor more accurate.

There are two separate options.

### Smooth Previous Readings

This only changes the **history** on the chart, so it is quite safe to use. Choose **Light**, **Medium** or **Strong**.

You can also choose the **Algorithm**. If you don't know which one to use, leave **Savitzky-Golay**, which is the default.

| Algorithm | Result |
| --- | --- |
| **Savitzky-Golay** | Smooth, but it keeps the shape of the highs and lows. It also removes single jumps. |
| **Exponential** | Mostly calms the recent changes |
| **Kalman** | The smoothest line |
| **LOESS** | Follows quick rises and falls well |

### Smooth Latest Reading

This changes your **current** value, by using the readings from the last 10 to 20 minutes.

!!! warning
    When your glucose is falling quickly, the smoothed value can be **behind** the real one, so your Low alarm can sound later. We would recommend that you leave this **Off** unless your sensor is very noisy.

The arrow and the Fast Drop and Fast Rise alarms also use the smoothed values.

## Reading frequency

If your sensor sends a reading every minute, you can enable **5-minute readings** to see only one every 5 minutes.

## Apply the changes

1. In **Apply From**, choose **Now** or a period in the past.
2. Read the message below. It tells you if the readings that are already in Nightscout or Dexcom Share will be changed too.
3. Select **Apply**.

If it's the first time, choose **Now** and see how it goes for some hours.

## Check it every day, and with each new sensor

An adjustment is only correct for **this** sensor. The next one will be different. When you change the sensor, turn off the adjustment and compare the new one with your meter first.

## See the original values

- Hold your finger on the **Glucose Adjustments** button on **Home** to see them for a moment.
- Enable **Original Values** in **Settings > General > Home Screen** to always have them on the chart.
- Open [Glucose Readings](glucoseReadings.md) to see both of them for each reading.

## What do the other apps receive?

| Service | What is sent |
| --- | --- |
| Nightscout and Dexcom Share | The adjusted value |
| Loop, iAPS and Trio | The value with the offset and curve, but **without** smoothing by default. See [OS-AID Share](../services/osAidShare.md#glucose-adjustments-and-shared-values). |
