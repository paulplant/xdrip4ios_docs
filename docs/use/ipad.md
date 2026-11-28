# iPad use

xDrip4iOS adapts its main screens to the available iPad window size. The same tabs, data sources, alerts, treatments, statistics, and settings remain available.

## Navigation

On iPadOS 18 or later, the main tabs can appear across the top or in a sidebar. Select Home, Treatments, Statistics, Devices, or Settings in the same way as on iPhone.

Settings uses a sidebar and detail area. Select a settings category in the sidebar to open it. Devices also uses the wider screen to keep navigation and device information clear.

## Home dashboard

Home uses a dashboard layout in both portrait and landscape. Depending on the window width, the current glucose and compact statistics appear together or one above the other.

The main chart uses the remaining space. Portrait also shows an Ambulatory Glucose Profile below the chart when enough history is available.

To compare one day with recent history:

1. Open **Home** and rotate the iPad to landscape.
2. Select the expand button on the main chart.
3. Choose the comparison period and move between days to review the selected day against recent history.

The expanded Ambulatory Glucose Profile also shows Time in Range, average glucose, and coefficient of variation.

When **Therapy** is enabled, available therapy charts appear beside the expanded AGP. They can include temporary basal, IOB, and COB history. The exact charts depend on the data available from the configured source.

![Expanded AGP with Therapy enabled, including basal, IOB, and COB charts](../img/screenshots/ios/ipad-agp-therapy-enabled.jpg)

*Therapy enabled: the glucose profile remains on the left while the available therapy history appears on the right.*

![Expanded AGP with Therapy disabled](../img/screenshots/ios/ipad-agp-therapy-disabled.jpg)

*Therapy disabled: the AGP and its summary remain, without the therapy charts.*

!!! note "Example data"
    These screenshots show one user's readings and therapy history. The values are examples, not glucose targets or dosing guidance.

To show or hide these additional charts, change **Therapy** in **Settings > General > Home Screen** or use **Quick Show/Hide**. Turning it off only hides therapy information. It does not remove stored treatment or pump data, and it does not change the glucose history used by the AGP.

[Clock Mode](screenLock.md) places the glucose reading and optional clock above the chart. They are stacked in portrait and placed beside each other in landscape. On iPad, Clock Mode uses a temporary five-hour chart range in landscape and a three-hour range in portrait. It hides treatment markers and returns to the saved chart range when Clock Mode ends.

## Treatments, Statistics, and reports

On wider windows, Treatments places its date and filter controls beside the treatment list. Statistics can show related cards and charts beside each other. Report options and the PDF preview open in a larger window.

The calculations, report contents, and available actions do not change because of the layout.

## Smaller iPad windows

When xDrip4iOS is used in a narrow window, it changes to a compact layout. Larger accessibility text can also use the compact layout so that information remains readable.

The iPad interface supports portrait and landscape. The iPhone rotation setting does not limit iPad orientation.

!!! tip

    If the iPad is in landscape but Home still looks cramped, check whether it is in a narrow app window. xDrip4iOS switches to a compact layout when there is not enough width.

Some functions depend on device hardware or another Apple device. For example, an Apple Watch pairs with an iPhone, and direct Libre setup requires NFC.
