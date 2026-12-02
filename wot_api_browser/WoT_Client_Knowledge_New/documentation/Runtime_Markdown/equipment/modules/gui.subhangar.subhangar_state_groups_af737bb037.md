# gui.subhangar.subhangar_state_groups

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.subhangar.subhangar_state_groups
- **Objects:** 14
- **Updated:** 2026-12-02 11:17:40

## Objects

### gui.subhangar.subhangar_state_groups

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/subhangar/subhangar_state_groups.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CameraMover", 
    "Enum", 
    "SmoothCameraMover", 
    "SubhangarStateGroupConfig", 
    "SubhangarStateGroupConfigProvider", 
    "SubhangarStateGroups"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.subhangar.subhangar_state_groups.CameraMover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "moveCamera", 
    "moveCameraFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.subhangar.subhangar_state_groups.CameraMover.moveCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraManager, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_state_groups.CameraMover"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.subhangar.subhangar_state_groups.CameraMover.moveCameraFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_state_groups.CameraMover"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.subhangar.subhangar_state_groups.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.subhangar.subhangar_state_groups.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_state_groups.Enum"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.subhangar.subhangar_state_groups.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_state_groups.Enum"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.subhangar.subhangar_state_groups.SmoothCameraMover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "moveCamera"
  ], 
  "bases": [
    "gui.subhangar.subhangar_state_groups.CameraMover"
  ]
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.subhangar.subhangar_state_groups.SmoothCameraMover.moveCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraManager, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_state_groups.SmoothCameraMover"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.subhangar.subhangar_state_groups.SubhangarStateGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "Comp7PostBattleCommon", 
    "Comp7PostBattleDefeat", 
    "Comp7PostBattleLarge", 
    "Comp7PostBattleMedium", 
    "Comp7PostBattleSmall", 
    "Comp7PostBattleVictory", 
    "Customization", 
    "PersonalMissions", 
    "PetDenStorage", 
    "PostBattleCommon", 
    "PostBattleDefeat", 
    "PostBattleLarge", 
    "PostBattleMedium", 
    "PostBattleSmall", 
    "PostBattleVictory", 
    "VehicleHub", 
    "VehicleHubArmorLargeTank", 
    "VehicleHubArmorMediumTank", 
    "VehicleHubArmorSmallTank", 
    "VehicleHubModulesLargeTank", 
    "VehicleHubModulesMediumTank", 
    "VehicleHubModulesSmallTank", 
    "VehicleHubOverviewLargeTank", 
    "VehicleHubOverviewMediumTank", 
    "VehicleHubOverviewSmallTank", 
    "VehicleHubStatsLargeTank", 
    "VehicleHubStatsMediumTank", 
    "VehicleHubStatsSmallTank", 
    "VehicleHubUpgradesLargeTank", 
    "VehicleHubUpgradesMediumTank", 
    "VehicleHubUpgradesSmallTank", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.subhangar.subhangar_state_groups.SubhangarStateGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_state_groups.SubhangarStateGroups"
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- gui.subhangar.subhangar_state_groups.SubhangarStateGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.subhangar.subhangar_state_groups.SubhangarStateGroups - **DECLARES_METHOD** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroups._member_type_ (Runtime class dictionary)
- gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider - **DECLARES_METHOD** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.subhangar.subhangar_state_groups.SmoothCameraMover - **INHERITS** -> gui.subhangar.subhangar_state_groups.CameraMover (Runtime class __bases__)
- gui.subhangar.subhangar_state_groups.SmoothCameraMover - **DECLARES_METHOD** -> gui.subhangar.subhangar_state_groups.SmoothCameraMover.moveCamera (Runtime class dictionary)
- gui.subhangar.subhangar_state_groups.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_state_groups.Enum - **DECLARES_METHOD** -> gui.subhangar.subhangar_state_groups.Enum._member_type_ (Runtime class dictionary)
- gui.subhangar.subhangar_state_groups.Enum - **DECLARES_METHOD** -> gui.subhangar.subhangar_state_groups.Enum._convert (Runtime class dictionary)
- gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_state_groups.CameraMover - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_state_groups.CameraMover - **DECLARES_METHOD** -> gui.subhangar.subhangar_state_groups.CameraMover.moveCamera (Runtime class dictionary)
- gui.subhangar.subhangar_state_groups.CameraMover - **DECLARES_METHOD** -> gui.subhangar.subhangar_state_groups.CameraMover.moveCameraFailed (Runtime class dictionary)