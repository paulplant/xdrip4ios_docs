# Glucose Adjustments

Glucose Adjustments can change or smooth the values shown by xDrip4iOS. The original readings remain stored.

!!! warning "xDrip4iOS values will be different"
    If xDrip4iOS uses a Dexcom sensor in **Coexistence Mode** or receives readings in **Follower** mode, it receives glucose values from another app or service. Enabling an adjustment or either smoothing option can change the values displayed by xDrip4iOS. The values in xDrip4iOS will then differ from the original data source. This is expected.

    Disable adjustments and both smoothing options to display the original values. You can also enable **Original Values** to compare the original and changed values.

    From 7.3.0, **OS-AID Share** sends the latest value before smoothing by default. See [Glucose Adjustments and shared values](../services/osAidShare.md#glucose-adjustments-and-shared-values).

Select **Glucose Adjustments** in the toolbar at the top of **Home**. Use **Preview Hours** to choose 5, 8, 12, or 24 hours of readings before changing the settings.

From 7.3.0, expand **Offset & Curve**, **Smooth Previous Readings**, or **Smooth Latest Reading** to see its controls. Version 7.2.1 shows separate **Glucose Adjustment**, **Curve Adjustment**, and **Glucose Smoothing** sections.

## Offset and curve

Glucose Adjustment is intended for sensors and follower sources that cannot be calibrated directly.

It is different from sensor calibration. Calibration changes how the sensor or xDrip algorithm calculates glucose. Adjustment changes the completed glucose value afterwards.

If the active sensor already has a suitable calibration process, xDrip4iOS disables Adjustment. This prevents two different correction systems from being applied to the same glucose values.

Adjustment is available for compatible factory-calibrated sensors and follower data sources. Under **Offset & Curve**, set **Mode** to **Offset**, **Curve**, or **Both**. Choose **Off** to disable both adjustments. In 7.2.1, enable **Glucose Adjustment** for Offset and **Curve Adjustment** for Scale and Emphasis.

### Add BG checks first

1. In **Treatments**, select **+ > Blood Glucose Check** and enter a meter result with the time it was taken. See [Add a treatment](treatments.md#add-a-treatment).
2. Add other real meter checks if you have them. Several recent checks at different glucose levels provide a better comparison than one check.
3. On **Home**, open **Glucose Adjustments** and set **Preview Hours** to include those checks.

The BG checks appear as reference points in the live preview. Adjust the controls until the adjusted glucose curve follows these reference values as closely as possible.

The app does not calculate Scale or Emphasis automatically from the BG checks. The BG checks provide the real blood glucose values that you use to evaluate the live preview.

The app recommends at least one BG check for Offset and at least two when you change Scale. If a check is outside the preview period, increase **Preview Hours** so it appears in the chart.

!!! warning
    Do not adjust the curve only because its shape looks better. The adjusted curve should be supported by reliable BG checks.

### Offset

Offset moves the complete glucose curve up or down by the same amount.

For example, an Offset of `+10 mg/dL` adds 10 mg/dL to every eligible reading. An Offset of `-10 mg/dL` subtracts 10 mg/dL.

You can set the Offset in two ways:

- Use the plus and minus buttons to move the value up or down.
- Select the glucose value shown beside Offset and enter a current BG value. xDrip4iOS calculates the required Offset automatically.

xDrip4iOS warns when the offset is greater than 30 mg/dL in either direction and blocks offsets greater than 50 mg/dL in either direction. In mmol/L, the corresponding amounts are about 1.7 and 2.8 mmol/L. Review any large difference against a BG check taken when glucose is stable.

Offset is usually sufficient when the sensor curve has the correct overall shape but remains consistently above or below the BG checks.

### Scale

Some sensors produce a glucose curve that appears flatter or more exaggerated than the BG checks.

Scale changes the distance between lower and higher glucose values:

- `1.00` keeps the original range.
- A Scale below `1.00` pulls the curve inwards and reduces the difference between lower and higher values.
- A Scale above `1.00` stretches the curve outwards and increases the difference between lower and higher values.

For example, with Normal Emphasis and no Offset:

| Original | Scale 0.90 | Scale 1.10 |
| ---: | ---: | ---: |
| 70 mg/dL | 73 mg/dL | 67 mg/dL |
| 100 mg/dL | 100 mg/dL | 100 mg/dL |
| 200 mg/dL | 190 mg/dL | 210 mg/dL |

Use several BG checks at different glucose levels when changing Scale. The app warns when there are not enough BG checks visible in the preview.

Adjust Scale until the difference between the lower, in-range and higher parts of the curve matches the BG checks more closely.

### Emphasis

**Shape**, called **Emphasis** in 7.2.1, changes which part of the glucose range is affected most by Scale.

- **Normal** applies Scale around the middle of the glucose range.
- **Highs** biases the Scale effect towards higher glucose values.
- **Lows** biases the Scale effect towards lower glucose values.

Emphasis does not make a separate adjustment. It changes the centre around which Scale stretches or compresses the curve.

Emphasis has no effect when Scale is `1.00`.

### Suggested workflow

1. Select a preview period containing several recent BG checks.
2. Select **Offset** under **Offset & Curve > Mode**.
3. Set the Offset so the curve is generally aligned with the BG checks.
4. Compare the lower, in-range and higher parts of the curve.
5. If the curve is too flat or too exaggerated, switch the mode to **Both** and adjust Scale.
6. If the Scale correction is needed mainly at higher or lower values, change **Shape**.
7. Continue adjusting Offset and Scale while watching the live preview.
8. Apply from **Now** first, or apply to the selected historical period when you are satisfied with the preview.

It can take some practice to balance Offset, Scale and Emphasis. The live preview allows you to see the combined result before applying it.

## Smooth Previous Readings

Open **Smooth Previous Readings** and choose **Off**, **Light**, **Medium**, or **Strong** under **Mode**. In 7.2.1, these controls are under **Glucose Smoothing**, where **Enable** controls smoothing and **Strength** sets its level. Choose an **Algorithm** once smoothing is enabled.

- **Savitzky-Golay** is the default. It smooths short sections while keeping the general shape of peaks and troughs. From 7.3.0, it also reduces isolated spikes before smoothing.
- **Exponential** calms recent changes with less flattening.
- **Kalman** produces a steadier curve with more visible filtering.
- **LOESS** follows ramps and bends with a less rigid curve.

In 7.2.1, **Hampel + Savitzky-Golay** is a separate algorithm for reducing isolated spikes before smoothing.

Preview the result before applying it.

From 7.3.0, this setting smooths chart history as new readings arrive. Use **Smooth Latest Reading** to control the current value independently.

## Smooth Latest Reading

From 7.3.0, open **Smooth Latest Reading** and select **Light**, **Medium**, or **Strong** under **Mode**. Select **Off** to leave the latest value unsmoothed. This setting uses the last 10 to 20 minutes of readings. It can soften or delay a real change in the displayed glucose. The displayed value is also used for glucose alerts, so smoothing can change when they trigger. See [OS-AID Share](../services/osAidShare.md#glucose-adjustments-and-shared-values) for what an AID app receives.

The trend arrow, displayed change, and fast-change alarms use the displayed glucose values. Historical smoothing takes the latest reading into account while the separate **Smooth Latest Reading** setting controls its displayed value. The original glucose remains available for comparison.

## Reading frequency

Some sources provide readings more often than every five minutes. When **Reading Frequency** is shown, enable **5-minute readings** to use one visible reading approximately every five minutes. Nightscout and Apple Health have separate options for storing the extra readings.

## Apply the changes

Under **Apply From**, select **Now** or an available period of recent history, then select **Apply**. Applying to a previous period recalculates the displayed values for that period. Read any message below the selection because it states whether Nightscout or Dexcom Share data will also be updated.

## Original readings

Enable **Original Values** under **Settings > General > Home Screen** to compare them with the adjusted readings. You can also compare both values in **Glucose Readings**.

When adjustments are active, press and hold the Glucose Adjustments button on **Home** to show the original readings temporarily.

!!! warning
    Glucose Adjustments change the values shown by xDrip4iOS. They cannot correct a faulty sensor. Keep original readings visible while testing a change and confirm doubtful values with an approved meter.
