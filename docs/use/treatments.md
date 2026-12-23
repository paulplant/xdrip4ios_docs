# Treatments

The Treatments tab displays locally stored treatments and supported treatment entries downloaded from Nightscout or CareLink.

![Treatments tab with its date and treatment-type filters](../img/screenshots/ios/treatments-empty.png)

*An empty list means there are no visible treatments for the selected date and filter. It does not indicate a glucose connection problem.*

## Browse treatments

Use the date selector to choose a day. Use the filter to show the required treatment types. Select a row to view or edit it when editing is allowed.

If a treatment seems missing, check the selected date and filter before adding it again. This avoids duplicate entries when the treatment is stored but hidden by the current view.

The list can show insulin, carbohydrates, exercise, blood glucose checks, basal entries, basal injections, site changes, sensor starts, pump battery changes, and notes. CareLink automatic basal deliveries can also appear when CareLink is the selected treatment source. You can add insulin, carbohydrates, exercise, a blood glucose check, a basal injection, or a note from xDrip4iOS.

The filter choices are saved. If a treatment appears to be missing, check the selected date and enable its treatment type in the filter.

The small bolus threshold under **Settings > General > Treatments** can identify very small boluses in the list. It does not hide or change the stored treatment. The same settings control small treatment labels and marker sizes on the Home chart. See [Treatment settings](treatmentSettings.md).

On wider iPad windows, the date and filter controls appear beside the treatment list. The available treatment types and editing rules are unchanged.

## Add a treatment

1. Select the add button.
2. Select the treatment type.
3. Confirm the date and time.
4. Enter the value when the selected type requires one.
5. Review **Entered By**. For a **Note** entry, enter the note text.
6. Select **Save**.

![Choose the type of treatment to add](../img/screenshots/ios/treatment-types.png)

Use the unit shown beside the value. Insulin and carbohydrate entries do not use the glucose unit.

- **Insulin** records an insulin amount in units.
- **Carbohydrates** records an amount in grams.
- **Exercise** records a duration in minutes.
- **Blood Glucose Check** records a meter value in the selected glucose unit. From 7.3.0, the app rejects an entry outside the app's accepted glucose range.
- **Basal (Injection)** records a long-acting basal insulin injection in 0.5 U steps up to 150 U. The smallest accepted amount is 0.5 U. Enter the insulin type, such as Tresiba. The previous basal amount and insulin type are filled in when you add the next basal injection. Check both values before saving.
- **Note** records text without requiring a numeric value.

![Blood Glucose Check entry form with date, time, glucose value, and entered-by fields](../img/screenshots/ios/blood-glucose-check-form-synthetic.png)

*This simulator example uses a synthetic value of 120 mg/dL. Enter the value from your meter and the time you took the check. Do not copy the example value.*

If you use [Glucose Adjustments](glucoseAdjustments.md), recent BG checks appear as reference points in its preview.

![Bolus form with the dose and date fields](../img/screenshots/ios/treatment-bolus-form.png)

![Carbohydrate form with the amount and date fields](../img/screenshots/ios/treatment-carbs-form.png)

## Import from a pen or meter

You can import insulin doses from [NovoPen 6 and NovoPen Echo Plus](../connect/novoPen.md) and glucose checks or ketones from the [CareSens Dual meter](../connect/careSensDual.md).

To enter a blood ketone result manually, select **+ > Ketones** and enter the meter result in mmol/L. Ketone entries are stored locally.

## Edit or delete a treatment

Select a treatment to open it. Change the available fields and save, or select the delete control. A swipe action can also delete an eligible row.

Insulin, carbohydrates, exercise, blood glucose checks, basal injections, and notes can be edited. Pump basal, automatic basal, site change, sensor start, and pump battery entries are read-only because they describe events imported from another system.

!!! warning
    Deleting a treatment cannot be undone in xDrip4iOS. If Nightscout synchronisation is enabled, a local change can also be uploaded or reflected in Nightscout.

## Nightscout synchronisation

When Nightscout treatment sync is active, a treatment added, changed, or deleted in xDrip4iOS is sent to Nightscout. If a recently synchronised treatment is deleted from Nightscout, xDrip4iOS confirms that deletion and removes its local copy.

A treatment can include information about who entered it. Avoid creating the same event in several apps unless you understand how your Nightscout setup prevents duplicates.

CareLink treatments are imported when **Pump & Treatments** is set to **Automatic** or `CareLink` and CareLink is the active glucose source. Changing the **Automatic Basal** display between **Basal Pulses** and **Temp Basals** changes the chart only. It does not change the stored delivered insulin.

## IOB and COB estimates

xDrip4iOS can estimate insulin on board from recorded bolus insulin and carbohydrates on board from recorded carbohydrate treatments. Basal injections are not included in the IOB estimate.

Open **Settings > General > Treatments** to select the insulin type and carbohydrate duration. See [Treatment settings](treatmentSettings.md).

When Nightscout or CareLink provides a value, the online source remains responsible for that value. xDrip4iOS does not replace it with a local estimate during a temporary service gap.
