# gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages
- **Objects:** 7
- **Updated:** 2026-12-02 11:02:17

## Objects

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/telecom_rentals/telecom_rentals_browser_pages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "VEHICLE_RENTAL_SOUND_SPACE", 
    "VehicleRentalView", 
    "VehicleTelecomRentalView", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VEHICLE_RENTAL_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView"
}

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView"
}

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleTelecomRentalView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "webHandlers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView"
  ]
}

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleTelecomRentalView.webHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleTelecomRentalView"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleTelecomRentalView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleTelecomRentalView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleTelecomRentalView.webHandlers (Runtime class dictionary)