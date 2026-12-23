# NovoPen

If you use a **NovoPen 6** or a **NovoPen Echo Plus**, you can scan it with your iPhone to import your insulin doses. This way, you don't have to write them down.

These two pens remember each dose that you give. xDrip4iOS reads this memory with NFC, in the same way as you would scan a Libre sensor. It can't change anything in the pen.

You need an iPhone with **NFC**. An iPad can't scan the pen.

## Add a pen

You only have to do this once for each pen.

1. Open **Devices > + > NovoPen** and select your model.
2. Choose the **colour** of the pen. This helps you to recognise it if you have more than one.
3. Choose the **treatment type**. Select **Bolus** for a fast insulin that you take with meals, or **Basal** for a slow insulin that you take once or twice a day.
4. Choose the **name** of the insulin.
5. Select the scan button at the top right of the screen.
6. Hold the **display end** of the pen near the **top** of the iPhone, until the scan has finished.

!!! warning
    Be careful with the treatment type. If you choose the wrong one, the app will show the wrong active insulin.

## Import doses

1. Open **Treatments** and select the pen scan button.
2. Hold the pen near the top of the iPhone until the scan has finished.
3. Check that the doses and the times are correct.
4. Select **OK** or **Import**.

You will see the doses in the **Treatments** list with **NovoPen** in **Entered By**. If you have enabled it, they are also sent to Nightscout.

You don't need to scan after each dose. Once a day is enough if you only want to have a record. If you want to see your active insulin (IOB) correctly, scan the pen after each dose.

### Which doses are imported?

Open the pen in **Devices** and select **Import mode**:

| Mode | First scan | After that |
| --- | --- | --- |
| **Automatic** | Up to the last 7 days | Only the new ones. You just need to confirm. |
| **Review first** | Only the doses from today | Only the new ones. You choose which ones to keep. |

If a dose looks like one that you have already entered by hand, the app will always ask you.

### Purge shots

Before you inject, you should test the pen by shooting 1 or 2 units into the air. This is called a *purge* or safety shot. As this insulin doesn't go into your body, it shouldn't be counted.

xDrip4iOS tries to recognise them. If there is a shot of **2 units or less** and another one in the next **10 seconds**, it thinks that the first one was a purge. You can change this limit to 3 or 4 units for each pen, in **Purge limit**.

!!! warning
    The app can make a mistake, for example if you wait for longer between the two shots, or if you really inject a very small dose. **Always check the list before you import it.**

## If an import is incomplete

If you move the pen during the scan, nothing is imported. Just scan it again.

You can see the last scans in **Devices**, by selecting the pen and then **Recent scans**.

If you delete the pen from **Devices** or you clear the scan history, the doses that you have already imported stay in **Treatments**.
