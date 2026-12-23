# Treatments

If you record your insulin and your carbs, xDrip4iOS can estimate how much of them is still working. In this page, we will go through the settings for this. You will find them in **Settings > General > Treatments**.

If you want to know how to add a treatment, go to [Treatments](treatments.md).

## What are IOB and COB?

- **IOB** (Insulin On Board) is the insulin that you have injected and that is still lowering your glucose.
- **COB** (Carbs On Board) are the carbs that you have eaten and that are still raising your glucose.

Let's imagine that you injected 4 units one hour ago and you want to correct a high value. If you see an IOB of 2.8, it means that most of that insulin is still working, so you might not need as much as you think.

!!! warning "This is only an estimate"
    The app calculates it from what **you** have entered. If you forget to write down an injection, the IOB will be wrong. Never use it as the only reason to inject insulin.

![Treatment settings for local IOB and COB estimates](../img/screenshots/ios/treatment-settings.png)

## Insulin Type

Choose the **fast** insulin that you use with your meals:

- `NovoRapid`
- `Fiasp`, which is faster
- `Lyumjev`, which is the fastest of the three.

If yours isn't in the list, Humalog and Apidra work in a similar way to NovoRapid. Ask your diabetes team if you are not sure.

Your slow insulin (basal) is not included in the IOB.

## Carb Duration

Choose how many hours your carbs normally take to be absorbed, from 2 to 8.

| Hours | When to use it |
| --- | --- |
| 2 to 3 | You normally eat fast carbs |
| 4 to 6 | Normal meals. This is a good place to start. |
| 7 to 8 | Your digestion is slower, for example with some GLP-1 medication or gastroparesis |

It is the same for all of your meals. In real life, a juice is absorbed in minutes and a pizza can take many hours, so please understand that this is just an average.

## Treatment Thresholds

If you use an AID system, it can give you a lot of very small doses and the chart will be full of numbers. With these options, you can hide the numbers of the small ones:

- **Small Bolus**: hide the number if it is below 0.5 or 1.0 units.
- **Small Carbs**: hide the number if it is below 5 or 10 grams.

Only the number is hidden. The treatment is still there and it is still counted. Select **None** to see all of them.

## Treatment Scale

This changes the size of the treatments on the chart.

- **Standard** is the best option for most people.
- **Small Doses** makes it easier to see the difference between small amounts. This is useful for young children.

![Treatment Scale and the small-dose marker explanation](../img/screenshots/ios/treatment-settings-scale.png)

## Why can't I change it?

If you see **Automatic**, the value is coming from your AID system or your pump, by Nightscout or CareLink. That system knows much more about your insulin than xDrip4iOS, so the app will not calculate its own value.

If that connection stops for some time, xDrip4iOS will **not** replace it with an estimate. This is done on purpose, so that you don't confuse the two.

With CareLink, you can still change **Carb Duration**, because CareLink doesn't provide the COB.

## Where can I see them?

You will see them on **Home**. If you select a value that was calculated by the app, it will tell you that it is an estimate and which settings it used.

To see them as curves on the chart, enable **Therapy** and **IOB/COB Curves** in [Home Screen settings](homeScreen.md). They can also be shown in the [Live Activity](../display/widgetsLiveActivities.md).

The estimates are not sent to your AID system and they are not included in the PDF report.
