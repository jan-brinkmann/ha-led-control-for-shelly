[Deutsche Dokumentation](README.de.md)

*Please leave a* :star: *if you find this integration useful!* :blush:

# LED Control for Shelly

![LED Control for Shelly banner](docs/banner.png)

[![Listed in the Home Assistant Marketplace catalog](https://img.shields.io/badge/Marketplace-In%20catalog-2e7d32?logo=homeassistant&logoColor=white)](https://github.com/hacs/default/pull/15805)
[![Reported Home Assistant installations](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fanalytics.home-assistant.io%2Fcustom_integrations.json&query=%24.led_control_for_shelly.total&label=usage&suffix=%20installs&logo=homeassistant&logoColor=white&cacheSeconds=15600)](https://analytics.home-assistant.io/integrations/)
[![Latest release](https://img.shields.io/github/v/release/jan-brinkmann/ha-led-control-for-shelly?label=release)](https://github.com/jan-brinkmann/ha-led-control-for-shelly/releases/latest)
![Commits since the latest release](https://img.shields.io/github/commits-since/jan-brinkmann/ha-led-control-for-shelly/latest)
[![Monthly commit activity](https://img.shields.io/github/commit-activity/m/jan-brinkmann/ha-led-control-for-shelly)](https://github.com/jan-brinkmann/ha-led-control-for-shelly/commits/main)
[![Marketplace validation status](https://img.shields.io/github/actions/workflow/status/jan-brinkmann/ha-led-control-for-shelly/validate.yml?branch=main&label=Validate&logo=github&logoColor=white)](https://github.com/jan-brinkmann/ha-led-control-for-shelly/actions/workflows/validate.yml)

**LED Control for Shelly** brings the status LED controls of compatible Shelly plugs to Home Assistant. Depending on the model, you can switch LED indication, adjust its color and brightness, or schedule night mode. The integration works locally alongside Home Assistant's Shelly and Z-Wave JS integrations.

## Features

- Turn the status LED on and off from dashboards, scenes and automations.
- Choose an LED display based on power consumption or the plug's on/off state.
- Set separate colors and brightness for when the plug is on or off.
- Schedule night mode to dim the LED or turn it off at night.
- View the current LED brightness and night-mode status, with brightness history in Home Assistant.

## Supported devices

| Shelly model | Supported LED controls |
| --- | --- |
| Plus Plug S (v1 and v2), Plus Plug UK, Plug S (MTR) Gen3, AZ Plug, Outdoor Plug S Gen3, Plug M Gen3, Plug US Gen4 | On/off, power and switch-state indications, RGB and brightness for each relay state, scheduled night mode and brightness/activity sensors. |
| Plug PM Gen3 | On/off, power or custom-color indication, brightness, scheduled night mode and brightness/activity sensors. Its always-on outlet has one RGB and brightness preset. |
| Plug, Plug E, Plug S, Plug US (Gen1) | Independent on/off controls for network or output indication, according to the settings exposed by the firmware. |
| Wave Plug S, Wave Plug UK, Wave Plug US, Wave Outdoor Plug S, including LR variants | On/off and dimming when Z-Wave JS reports support for 0–100% on LED parameter 105. Wave Plug S requires firmware 11.04 or later, and Wave Plug UK requires 12.00 or later. |

Plus Plug IT, Plus Plug US and Plug CN Gen3 have status LEDs. Shelly's public APIs for these models do not document a way to configure them.

<!-- ha-marketplace:exclude-start -->

## Installation

### Through the Marketplace

LED Control for Shelly is available in the Marketplace catalog. You can install it without connecting a GitHub account.

[![Open LED Control for Shelly in the Home Assistant Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=jan-brinkmann&repository=ha-led-control-for-shelly&category=integration)

1. In Home Assistant, open **Settings → Marketplace** and search for **LED Control for Shelly**.
2. Open **LED Control for Shelly**, select **Install**, and confirm the installation. Restart Home Assistant if prompted.

If you previously added LED Control for Shelly from a link, the Marketplace automatically switches to the catalog entry.

### Manual installation

1. Download and extract the source archive from the [latest release](https://github.com/jan-brinkmann/ha-led-control-for-shelly/releases/latest).
2. Copy the `custom_components/led_control_for_shelly` folder into your Home Assistant configuration's `custom_components` folder.
3. Restart Home Assistant.

<!-- ha-marketplace:exclude-end -->

## Setup

1. If the Marketplace opens the setup dialog after installation, continue with the instructions for your device below. Otherwise, open **Settings → Devices & services → Add integration** and select **LED Control for Shelly**.
2. For a Wi-Fi plug, enter its local hostname or IP address. Enter the device credentials if login protection is enabled. The default username is `admin`.
3. For a Wave plug, first pair it with **Z-Wave JS**. Then choose **Wave plug (Z-Wave JS)** in LED Control for Shelly and select the paired device.

Repeat these steps for each Shelly you want to add. Devices are added manually.

To update a Wi-Fi Shelly’s address or credentials, go to **Settings → Devices & services → LED Control for Shelly** and choose **Reconfigure** from the entry’s three-dot menu. Leave the password field blank to keep the saved password. If you turned off login protection on the Shelly itself, select **Remove saved credentials**. Home Assistant verifies the connection settings and reloads the existing entry, preserving its entities and automations.

## Usage

Open the device under **Settings → Devices & services → LED Control for Shelly**. Its controls are also available in dashboards, scenes and automations.

| Control | What it does |
| --- | --- |
| **Status LED** | Turns LED indication on or off. On Wave plugs, it also sets the LED intensity. |
| **Network LED / Output LED** | Enables the corresponding LED indication on a Gen1 plug. The light state reflects the enable setting. |
| **LED indication mode** | Selects **Power consumption** or **Switch state**. Selecting a mode enables LED indication. |
| **LED color when relay is on / off** or **Custom LED color** | Sets color and brightness in the corresponding indication mode. The Plug PM Gen3 offers one preset in **Custom color** mode. |
| **Normal brightness** | Sets brightness outside night mode from 0 to 100%. In **Switch state** mode, it sets brightness for the plug's current on/off state. |
| **Use night mode** | Enables the night-mode schedule. |
| **Night mode start / end** and **Night mode brightness** | Set the schedule and brightness. Use 0% to turn the LED off during night mode. |
| **Night mode active** | Shows whether the scheduled night mode is currently active. |
| **Status LED brightness** | Shows the current brightness in percent, including night mode, and provides a history. |

In **Power consumption** mode, Shelly chooses the color automatically. Power-consumption indication goes out when a supported plug's relay is off. The Plug PM Gen3 always supplies power to its outlet.

Night mode follows the Shelly's local time and can run across midnight. **Status LED brightness** is calculated from the device settings and state.

If you also use the official Shelly integration, Home Assistant shows a separate device entry for the LED controls. This is normal.

## Help

- **Cannot connect?** Check that the Shelly is online and its web interface is reachable from the Home Assistant network.
- **Login failed?** Check the device password and use Home Assistant's reauthentication prompt if it appears.
- **Night-mode status is unknown?** Check that the Shelly's clock is set correctly.
- **Changed settings in the Shelly web interface?** They update automatically in Home Assistant; allow up to five minutes if an update is delayed.

For implementation details, see [Technical decisions](docs/architecture.md).

## Disclaimer

This is an independent, unofficial, community-developed open-source project.

It is not affiliated with, endorsed by, sponsored by, or supported by Shelly Group, the Home Assistant project, or the Open Home Foundation.

This custom integration is separate from the official Shelly integration for Home Assistant and does not replace it.

All product names and trademarks belong to their respective owners. The names "Shelly" and "Home Assistant" are used solely to identify compatibility and describe the intended purpose of this software.

## License

This project is released under the [MIT License](LICENSE). In particular, the
license permits private and commercial use, modification, further development,
and redistribution. The copyright notice and license text must be retained in
copies or substantial portions of the software.

Parts of this project were created with the assistance of generative AI,
including OpenAI Codex, and subsequently reviewed and revised by a human. This
does not impose any additional restrictions beyond the MIT License.
