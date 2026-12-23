# NovoPen

Use NFC to import recorded doses from a NovoPen 6 or NovoPen Echo Plus into **Treatments**.

## Add a pen

1. On the iPhone, open **Devices > + > NovoPen** and select your pen model.
2. Set the colour, treatment type, and insulin name. Choose the treatment type that matches the insulin in the pen.
3. Select the scan button in the top-right corner and hold the display end of the pen near the top of the iPhone.

A successful scan saves the pen and opens its device page. Repeat for each pen you use.

## Import doses

Open **Treatments** and select the pen scan button. Hold the registered pen near the top of the iPhone until the scan finishes. You can also scan from the pen's page in **Devices**.

To choose how imports work, open the pen in **Devices** and change **Import mode**:

- **Automatic** proposes which entries to import. Select **OK** to accept the proposal or **Manual review** to check and change it.
- **Review first** opens the dose list for every scan with new entries. Select the doses to keep and tap **Import**.

Check the dose times and amounts before saving.

A purge shot primes the pen and should be excluded from treatment history. The app can suggest a purge when a shot is at or below that pen's **Purge limit** and another shot follows within ten seconds. The default limit is 2 U. You can select 3 U or 4 U for that pen. Check the suggestions against the doses you actually took.

Imported doses appear as bolus or basal injection treatments, with **NovoPen** in **Entered By**. They can sync to Nightscout when treatment synchronisation is enabled. If a Nightscout entry could match doses from several pens, review the entries before importing.

## If an import is incomplete

Open the pen in **Devices** and select **Recent scans** to check the outcome. Scan again after an interrupted or incomplete read. Closing a proposal without importing leaves its doses available for the next scan. Clearing scan history or forgetting a pen leaves previously imported treatments in **Treatments**.
