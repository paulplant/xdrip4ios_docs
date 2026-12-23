# Statistics

The **Statistics** tab helps you to see how your glucose has been during the last days, weeks or months. You can also create a PDF report for your doctor.

![Statistics tab when there is not enough stored CGM history](../img/screenshots/ios/statistics-no-data.png)

If you have just installed the app, you will see this message. Wait for some days, or [import your history from Nightscout](../services/nightscout.md#import-nightscout-history).

## Choose a period

At the top of the screen, you can choose 7, 30, 60, 90, 180 or 365 days. If you can't select one of them, there aren't enough readings for it yet.

By default, xDrip4iOS only keeps the last **90 days**. If you want to see more, change it in [Data Retention](dataManagement.md#data-retention).

Then swipe to change between **Summary** and **Trends**.

## Summary

| Value | What it means | The usual goal for most adults |
| --- | --- | --- |
| **Time in Range** | How much time you spent between 70 and 180 mg/dL (3.9 to 10.0 mmol/L) | More than 70% |
| Time below range | How much time you were below 70 mg/dL (3.9 mmol/L) | Less than 4% |
| **Time in Tight Range** | How much time you spent between 70 and 140 mg/dL (3.9 to 7.8 mmol/L) | There isn't one for everybody |
| **Average** | Your average glucose | Depends on your GMI goal |
| **GMI** or **Estimated HbA1c** | An estimate of your HbA1c blood test | Less than 7% (53 mmol/mol) |
| **CV** | How much your glucose goes up and down | 36% or less |
| **Data Capture** | How many of the readings we have | More than 70% |

!!! important
    These goals are only the general ones. They can be different for children, older people and during pregnancy. **Your diabetes team decides which ones are right for you.** Please don't worry about one bad day.

Look at **Data Capture** first. If it is low, there are many gaps and the other values might not be real.

The percentages can be different from the ones on **Home**, because here we always use the standard ranges. See [Statistics settings](statisticsSettings.md).

## Trends

### Ambulatory Glucose Profile

This is also called **AGP**. It puts all of your days on top of each other, as if they were only one. This is the best way to find out **when** you normally have problems.

- The **line in the middle** is your usual glucose at that time of the day.
- The **shaded areas** show how different the days were. If they are wide, that time of the day is hard to predict.

For example, if the line goes up every day at 5 in the morning, or if the lower part of the shaded area is below 70 in the afternoon, you have found something to talk about with your doctor.

### The other charts

- **Glucose estimate** and **CV** show if you are getting better or worse over time.
- **Daily Pattern** shows the time in range for each day. The dashed line is at 70%.
- If you use Nightscout or CareLink, you can also see your average insulin and carbs per day.

## Create a PDF report

This is great for your next appointment.

1. Select **Generate Report** at the top of **Statistics**.
2. Choose the period. **90 days** is the best one for a normal appointment. If you have changed something recently, choose a shorter one.
3. If you want to, enter the name and the ID of the patient.
4. Choose the paper size and the language. It can be different from the language of your iPhone.
5. If you are going to send it by e-mail, enter a password.
6. Select **Generate Report**.
7. Check it and use the share button to print it or send it.

The report is available in English, Spanish, French, Dutch, German, Italian and Portuguese.

### What does it contain?

- Time in Range, average, GMI, CV and Data Capture
- your Ambulatory Glucose Profile
- a chart for each day
- how your GMI and CV have changed
- your average insulin and carbs, if they are available
- the sensors that you have used
- the last three days of your AID system or pump, if you use Nightscout or CareLink.

Some of the information depends on your system. For example, CareLink doesn't provide a curve for the carbs on board or the programmed basal profile.

!!! note
    The report has personal health information. It is created on your iPhone and it isn't sent to anybody unless you share it.
