# Treatments

In the **Treatments** tab, you can write down your insulin, carbs, exercise and other things that affect your glucose. You will then see them on your chart, which helps a lot to understand why your glucose went up or down.

It's optional. xDrip4iOS works perfectly without it.

![Treatments tab with its date and treatment-type filters](../img/screenshots/ios/treatments-empty.png)

## Add a treatment

1. Select the **+** button.
2. Choose the type.
3. Check the date and the time. If you ate 20 minutes ago, change it.
4. Enter the value.
5. Select **Save**.

![Choose the type of treatment to add](../img/screenshots/ios/treatment-types.png)

| Type | What to enter |
| --- | --- |
| **Insulin** | Your **fast** insulin, in units |
| **Carbohydrates** | In grams |
| **Exercise** | How long, in minutes |
| **Blood Glucose Check** | The result of your meter |
| **Ketones** | The result of your ketone meter, in mmol/L |
| **Basal (Injection)** | Your **slow** insulin, such as Lantus, Tresiba or Levemir, in steps of 0.5 units |
| **Note** | Anything that you want to remember, for example "new insulin" or "ill" |

!!! warning
    Be careful not to mix up **Insulin** and **Basal (Injection)**. If you enter 20 units of slow insulin as **Insulin**, the app will think that you have 20 units of fast insulin working.

![Bolus form with the dose and date fields](../img/screenshots/ios/treatment-bolus-form.png)

![Carbohydrate form with the amount and date fields](../img/screenshots/ios/treatment-carbs-form.png)

For your basal insulin, the app fills in the last dose for you. Check it before you save.

A **Blood Glucose Check** does not calibrate your sensor. It is only a note, and it is also used in [Glucose Adjustments](glucoseAdjustments.md). If you want to calibrate, see [When calibration is available](sensor.md#when-calibration-is-available).

![Blood Glucose Check entry form with date, time, glucose value, and entered-by fields](../img/screenshots/ios/blood-glucose-check-form-synthetic.png)

!!! note
    xDrip4iOS never tells you how much insulin you should inject. It only stores what you enter.

## Import from a pen or meter

You don't have to type everything. You can scan a [NovoPen 6 or NovoPen Echo Plus](../connect/novoPen.md) to import your insulin, or connect a [CareSens Dual](../connect/careSensDual.md) to import your blood glucose and ketones.

## I can't find a treatment

Before you add it again, check these two things:

1. Is the correct **day** selected?
2. Is this type of treatment enabled in the **filter**? The app remembers what you selected the last time.

## Edit or delete a treatment

Select a treatment to change it. To delete it, use the delete button or swipe to the left. **You can't undo this.**

You can't change the ones that come from your pump, such as the automatic basal or a site change, because they are the record of what the pump has done.

## Nightscout synchronisation

If you use [Nightscout](../services/nightscout.md), the treatments are the same in both places. If you add or delete one in xDrip4iOS, it is also added or deleted in Nightscout, and the other way round.

This is great for a family, but please agree who is going to write them down. Otherwise, you could have the same meal twice.

The **ketones** are not sent to Nightscout.

If you use CareLink, the treatments are imported from there when **Pump & Treatments** is set to **Automatic** or `CareLink`.

## IOB and COB estimates

With your treatments, the app can estimate how much insulin (IOB) and how many carbs (COB) are still working. You must write down **all** of them for this to be useful.

See [Treatment settings](treatmentSettings.md) to choose your insulin and to understand the limits.
