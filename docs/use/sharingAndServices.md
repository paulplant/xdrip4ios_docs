# Sharing and Services

In this section, you can send your readings to other places, such as Nightscout or Apple Health, or show them in a different way. You will find it in **Settings > Sharing and Services**.

Everything here is **optional** and it is disabled until you enable it.

![Sharing and Services options in Settings](../img/screenshots/ios/sharing-services-overview.png)

## What do I need?

| If you want to... | Use... |
| --- | --- |
| Let your family see your readings | [Nightscout](../services/nightscout.md), [Dexcom Share](../services/dexcomShare.md) or [Calendar Share](../services/calendarShare.md) |
| Have a copy of your data on the internet | [Nightscout](../services/nightscout.md) |
| See your glucose in the Health app | [Apple Health](../services/appleHealth.md) |
| See your glucose on more Apple Watch faces | [Contact Image](../display/contactImage.md) |
| Hear your glucose | [Speak Glucose](../display/speakGlucose.md) |
| Use your readings with Loop, iAPS or Trio | [OS-AID Share](../services/osAidShare.md) |
| See your glucose on a small screen | [M5Stack](../connect/devices.md) |

### How should I share with my family?

| | Nightscout | Dexcom Share | Calendar Share |
| --- | --- | --- | --- |
| Difficulty | You need to create a website | Easy, but you need the serial number of a Dexcom receiver | Easy |
| Cost | Depends on where you create it | Free | Free |
| Works with Android | Yes | Yes, with Dexcom Follow | No |
| Treatments and pump | Yes | No | No |
| Old readings | All of them | The last day | Only the recent ones |

If everybody has an iPhone, start with **Calendar Share**. If you want everything, use **Nightscout**.

## Before you start

1. Check that **Home** has a recent reading. If not, there is nothing to share.
2. Enable **one** service.
3. Wait for a new reading and check that it has arrived at the other side.
4. Only then, continue with the next one.

!!! important
    Never send the same readings to the same place with two different apps. You would see everything twice.

## What you can't do

- If you **follow** Dexcom Share, you can't send readings to Dexcom Share.
- If you **follow** a Shared Calendar, you can't use Calendar Share on the same iPhone.
- If you **follow** a Nightscout site, don't send the readings back to the same site.

Some sensors also have limits. In version 7.4.0, the readings of a Libre 2 from outside Europe are not sent to some of these services. See [Gen 2 differences](../connect/libre2.md#gen-2-differences).

## Who can see my readings?

Only the people and services that you choose. But remember that once your readings are in another service, xDrip4iOS can't delete them from there. If you want to stop sharing, disable the option here **and** remove the person in that service.
