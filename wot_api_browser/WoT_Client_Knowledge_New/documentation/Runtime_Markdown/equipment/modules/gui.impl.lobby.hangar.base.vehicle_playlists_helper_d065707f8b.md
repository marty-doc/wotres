# gui.impl.lobby.hangar.base.vehicle_playlists_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.base.vehicle_playlists_helper
- **Objects:** 9
- **Updated:** 2026-12-02 11:12:06

## Objects

### gui.impl.lobby.hangar.base.vehicle_playlists_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/base/vehicle_playlists_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DefaultVehiclePlaylistsGuiHelper", 
    "EmptyVehiclePlaylistsGuiHelper", 
    "IVehiclePlaylistsGuiHelper", 
    "RandomVehiclePlaylistsGuiHelper", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.DefaultVehiclePlaylistsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isPlaylistsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.DefaultVehiclePlaylistsGuiHelper.isPlaylistsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicle_playlists_helper.DefaultVehiclePlaylistsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.EmptyVehiclePlaylistsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isPlaylistsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.EmptyVehiclePlaylistsGuiHelper.isPlaylistsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicle_playlists_helper.EmptyVehiclePlaylistsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isPlaylistsSupported"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper.isPlaylistsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.RandomVehiclePlaylistsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isPlaylistsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.RandomVehiclePlaylistsGuiHelper.isPlaylistsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.vehicle_playlists_helper.RandomVehiclePlaylistsGuiHelper"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.hangar.base.vehicle_playlists_helper.EmptyVehiclePlaylistsGuiHelper - **INHERITS** -> gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.EmptyVehiclePlaylistsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicle_playlists_helper.EmptyVehiclePlaylistsGuiHelper.isPlaylistsSupported (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper.isPlaylistsSupported (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.RandomVehiclePlaylistsGuiHelper - **INHERITS** -> gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.RandomVehiclePlaylistsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicle_playlists_helper.RandomVehiclePlaylistsGuiHelper.isPlaylistsSupported (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.DefaultVehiclePlaylistsGuiHelper - **INHERITS** -> gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.DefaultVehiclePlaylistsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.vehicle_playlists_helper.DefaultVehiclePlaylistsGuiHelper.isPlaylistsSupported (Runtime class dictionary)