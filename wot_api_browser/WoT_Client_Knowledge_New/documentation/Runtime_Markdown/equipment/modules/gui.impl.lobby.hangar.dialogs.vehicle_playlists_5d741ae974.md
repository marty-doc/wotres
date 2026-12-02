# gui.impl.lobby.hangar.dialogs.vehicle_playlists

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.dialogs.vehicle_playlists
- **Objects:** 10
- **Updated:** 2026-12-02 11:12:07

## Objects

### gui.impl.lobby.hangar.dialogs.vehicle_playlists

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/dialogs/vehicle_playlists.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AsyncReturn", 
    "EMPTY_DIALOG_PARAMS", 
    "R", 
    "VehPlaylistsDialogType", 
    "absolute_import", 
    "showSaveBeforeLeavePlaylistDialog", 
    "showTypeParamConfirmDialog", 
    "showTypeParamPlaylistDialog", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.EMPTY_DIALOG_PARAMS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, XML and Game Configuration, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.VehPlaylistsDialogType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DELETE", 
    "IMPORT", 
    "SAVE_BEFORE_LEAVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.showSaveBeforeLeavePlaylistDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.showTypeParamConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.showTypeParamPlaylistDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.hangar.dialogs.vehicle_playlists.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.hangar.dialogs.vehicle_playlists.VehPlaylistsDialogType - **INHERITS** -> __builtin__.object (Runtime class __bases__)