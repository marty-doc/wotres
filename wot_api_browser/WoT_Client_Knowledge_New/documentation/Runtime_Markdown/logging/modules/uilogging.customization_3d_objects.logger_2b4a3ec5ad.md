# uilogging.customization_3d_objects.logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.customization_3d_objects.logger
- **Objects:** 152
- **Updated:** 2026-12-02 11:23:13

## Objects

### uilogging.customization_3d_objects.logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/customization_3d_objects/logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ATTACHMENT_TYPE_MAPPING", 
    "CUSTOMIZATION_CAROUSEL_MODE_MAPPING", 
    "CUSTOMIZATION_CAROUSEL_TAB_MAPPING", 
    "CustomizationActions", 
    "CustomizationAmmunitionPanelLogger", 
    "CustomizationBottomPanelLogger", 
    "CustomizationCarouselStates", 
    "CustomizationChamomileButtons", 
    "CustomizationFilterButtons", 
    "CustomizationFilterLogger", 
    "CustomizationFilterTypes", 
    "CustomizationHangarVehicleFilterLogger", 
    "CustomizationMainViewLogger", 
    "CustomizationMetricsLogger", 
    "CustomizationPropertySheetLogger", 
    "CustomizationRarityRewardViewLogger", 
    "CustomizationTabs", 
    "CustomizationTutorialStates", 
    "CustomizationViewKeys", 
    "FEATURE", 
    "FILTER_POPOVER_SECTION", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "MetricsLogger", 
    "REQ_CRITERIA", 
    "TYPE_CHECKING", 
    "VEHICLE_CUSTOMIZATION_FILTER_MAPPING", 
    "VehicleSidebarLogger", 
    "_TutorialMixin", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "ifUILoggingEnabled", 
    "isVehicleFilterNew", 
    "noexcept", 
    "vehicleHasSlot"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "CLOSE", 
    "OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationActions"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationAmmunitionPanelLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
    "uilogging.customization_3d_objects.logger._TutorialMixin"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CustomizationBottomPanelLogger__ctx", 
    "_CustomizationBottomPanelLogger__getCarouselState", 
    "_CustomizationBottomPanelLogger__needToLogFilterClick", 
    "_CustomizationBottomPanelLogger__service", 
    "onButtonClick", 
    "onHintButtonClick", 
    "onPrimaryFilterClick", 
    "onTabOpened", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
    "uilogging.customization_3d_objects.logger._TutorialMixin"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__getCarouselState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__needToLogFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onHintButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onPrimaryFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onTabOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger"
}

**Additional Topics:** User Interface, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger"
}

**Additional Topics:** User Interface, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationCarouselStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "NONE", 
    "NON_ZERO_STATE", 
    "TOTAL_ZERO_STATE", 
    "VEHICLE_ZERO_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### uilogging.customization_3d_objects.logger.CustomizationCarouselStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationCarouselStates"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### uilogging.customization_3d_objects.logger.CustomizationChamomileButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_SCALE", 
    "CLOSE", 
    "MOVE", 
    "REMOVE", 
    "ROTATE", 
    "SCALE_1X", 
    "SCALE_2X", 
    "SCALE_3X"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationFilterButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL_GROUPS", 
    "APPLIED", 
    "FANTASTICAL", 
    "GROUP_TEMPLATE", 
    "HISTORIC", 
    "IN_DEPOT", 
    "NON_HISTORIC", 
    "RARITY_TEMPLATE", 
    "RESET_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationFilterButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterButtons"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_CustomizationFilterLogger__ctx", 
    "_CustomizationFilterLogger__needToLogFilterClick", 
    "_CustomizationFilterLogger__service", 
    "onFilterClick", 
    "onGroupFilterClick", 
    "onPrimaryFilterClick", 
    "onRarityFilterClick", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger._CustomizationFilterLogger__needToLogFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onGroupFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onPrimaryFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onRarityFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationFilterTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GROUPS", 
    "PRIMARY", 
    "RARITY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationFilterTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterTypes"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onFilterButtonClick"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
    "uilogging.customization_3d_objects.logger._TutorialMixin"
  ]
}

**Additional Topics:** Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger.onFilterButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger"
}

**Additional Topics:** Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationMainViewLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onAnchorClick"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationMainViewLogger.onAnchorClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationMainViewLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_logAction", 
    "_parentScreen", 
    "onClick", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationMetricsLogger._logAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationMetricsLogger.onClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationMetricsLogger.onViewClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, User Interface

### uilogging.customization_3d_objects.logger.CustomizationMetricsLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, User Interface

### uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_CustomizationPropertySheetLogger__needToLogForSlot", 
    "onChamomileClick", 
    "onScaleClick"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger._CustomizationPropertySheetLogger__needToLogForSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger.onChamomileClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, button, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger.onScaleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationRarityRewardViewLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ALL", 
    "ALWAYS_ENABLED", 
    "ATTACHMENTS", 
    "CAMOUFLAGES", 
    "DEFAULT", 
    "EMBLEMS", 
    "INSCRIPTIONS", 
    "ITEM_TYPES", 
    "MODES", 
    "MODIFICATIONS", 
    "PAINTS", 
    "PROJECTION_DECALS", 
    "REGIONS", 
    "SLOT_TYPES", 
    "STAT_TRACKERS", 
    "STYLES", 
    "STYLES_2D", 
    "STYLES_3D", 
    "TABS_WITH_RARITY", 
    "TAB_NAMES", 
    "TAB_TO_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationTutorialStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IS_NOT_TUTORIAL", 
    "IS_TUTORIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationTutorialStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationTutorialStates"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationViewKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ATTACHMENTS_VIDEO", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_HANGAR_3D_SCENE", 
    "CUSTOMIZATION_RARITY_REWARD_VIEW", 
    "EXTERIOR", 
    "HANGAR", 
    "VEHICLES_LIST", 
    "VEHICLE_CAROUSEL", 
    "VEHICLE_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.CustomizationViewKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationViewKeys"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customization_3d_objects

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.FILTER_POPOVER_SECTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "HIDDEN", 
    "LEVELS", 
    "NATIONS", 
    "PROGRESSIONS", 
    "ROLES", 
    "ROLES_WITH_EXTRA", 
    "SPECIALS", 
    "TEXT_SEARCH", 
    "VEHICLE_TYPES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### uilogging.customization_3d_objects.logger.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### uilogging.customization_3d_objects.logger.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### uilogging.customization_3d_objects.logger.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### uilogging.customization_3d_objects.logger.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### uilogging.customization_3d_objects.logger.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### uilogging.customization_3d_objects.logger.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### uilogging.customization_3d_objects.logger.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### uilogging.customization_3d_objects.logger.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### uilogging.customization_3d_objects.logger.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### uilogging.customization_3d_objects.logger.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.MetricsLogger"
}

### uilogging.customization_3d_objects.logger.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicle Customization, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### uilogging.customization_3d_objects.logger.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.VehicleSidebarLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### uilogging.customization_3d_objects.logger._TutorialMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTutorialState", 
    "onHintButtonClick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger._TutorialMixin._getTutorialState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTutorial)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger._TutorialMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger._TutorialMixin.onHintButtonClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.customization_3d_objects.logger._TutorialMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### uilogging.customization_3d_objects.logger.ifUILoggingEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.isVehicleFilterNew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entry)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### uilogging.customization_3d_objects.logger.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### uilogging.customization_3d_objects.logger.vehicleHasSlot

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

## Relationships

- uilogging.customization_3d_objects.logger.CustomizationMetricsLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationMetricsLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger.onViewClose (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationMetricsLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger.onClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationMetricsLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger.onViewOpen (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationMetricsLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger._logAction (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onViewClose (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onGroupFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onRarityFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onPrimaryFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onViewOpen (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationFilterLogger._CustomizationFilterLogger__needToLogFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.buyItems (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.setDOFenabled (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.fini (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.createCtx (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.destroyCtx (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getCamouflages (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.resetHighlighting (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.closeCustomization (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getStyles (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.init (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.showCustomization (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getPaints (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.selectRegions (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getItems (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.stopHighlighter (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_PROPERTY** -> uilogging.customization_3d_objects.logger.ICustomizationService.isOver3dScene (Runtime property descriptor)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getHightlighter (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getAnchorParams (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.startHighlighter (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getSelectionMode (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.setDOFparams (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_PROPERTY** -> uilogging.customization_3d_objects.logger.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getItemByID (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.isRegionSelected (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getCtx (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.highlightRegions (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.getItemByCD (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.ICustomizationService.sellItem (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.VehicleSidebarLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.FILTER_POPOVER_SECTION - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger.onScaleClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger.onChamomileClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger._CustomizationPropertySheetLogger__needToLogForSlot (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger - **INHERITS** -> uilogging.customization_3d_objects.logger._TutorialMixin (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onViewClose (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__getCarouselState (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onTabOpened (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__needToLogFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onPrimaryFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onButtonClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onHintButtonClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onViewOpen (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationCarouselStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationCarouselStates - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationCarouselStates._member_type_ (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationTutorialStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationTutorialStates - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationTutorialStates._member_type_ (Runtime class dictionary)
- uilogging.customization_3d_objects.logger - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- uilogging.customization_3d_objects.logger.CustomizationFilterTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationFilterTypes - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationFilterTypes._member_type_ (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationActions - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationActions._member_type_ (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationChamomileButtons - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.customization_3d_objects.logger._TutorialMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.customization_3d_objects.logger._TutorialMixin - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger._TutorialMixin.onHintButtonClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger._TutorialMixin - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger._TutorialMixin._getTutorialState (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.MetricsLogger.log (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationRarityRewardViewLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger - **INHERITS** -> uilogging.customization_3d_objects.logger._TutorialMixin (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger.onFilterButtonClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationFilterButtons - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationFilterButtons._member_type_ (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationAmmunitionPanelLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationAmmunitionPanelLogger - **INHERITS** -> uilogging.customization_3d_objects.logger._TutorialMixin (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationViewKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationViewKeys - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationViewKeys._member_type_ (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.NONE (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.SHELL (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.SECRET (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.BADGE (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.ALL (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationMainViewLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationMainViewLogger - **DECLARES_METHOD** -> uilogging.customization_3d_objects.logger.CustomizationMainViewLogger.onAnchorClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)