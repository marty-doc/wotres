# gui.shared.tooltips.consumables_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.shared.tooltips.consumables_panel
- **Objects:** 200
- **Updated:** 2026-12-02 11:17:13

## Objects

### gui.shared.tooltips.consumables_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/tooltips/consumables_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "ASTERISK", 
    "Artefact", 
    "BULLET", 
    "BattleParams", 
    "CRITICAL_HIT_CHANCE_TYPE_DYN_PATH", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DASH", 
    "Equipment", 
    "GROUP_AND_LAYOUT", 
    "GUI_SETTINGS", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "IShellParamsBuilder", 
    "LIST_PREFIX", 
    "NO_DATA", 
    "R", 
    "SHELL_TYPES", 
    "ShellMode", 
    "ShellParams", 
    "TOOLTIP_FORMAT", 
    "TOOLTIP_NO_BODY_FORMAT", 
    "TYPE_CHECKING", 
    "TankSetupConstants", 
    "TankSetupGroupsId", 
    "TankSetupLayouts", 
    "VehicleMechanicKeys", 
    "_BustleFeedParamsBuilder", 
    "_ComplexMechanicParamsBuilder", 
    "_FootnoteCollector", 
    "_LowChargeShotParamsBuilder", 
    "_PARAM_BUILDERS", 
    "_PARAM_BUILDERS_BY_MECHANIC", 
    "_ShellCalibrationParamsBuilder", 
    "_ShellParamsSwitcherParamsBuilder", 
    "_StandardShellParamsBuilder", 
    "_formatPairOfValues", 
    "_formatPairOfValuesByTemplate", 
    "_getCriticalHitChanceBlock", 
    "_getEquipmentTooltipContent", 
    "_getNormalizationAngleBlock", 
    "_getPenetrationLossBlock", 
    "_getRicochetAngleBlock", 
    "_getShellMechanic", 
    "absolute_import", 
    "applyBoundFactors", 
    "backport", 
    "buildEquipmentSlotTooltipTextBySlotInfo", 
    "dependency", 
    "division", 
    "getBustleFeedModifiedShells", 
    "getShellCalibrationShells", 
    "getShellDescriptors", 
    "getShellParamsSwitcherModifiedShells", 
    "getShellTooltipsParamBuilder", 
    "getShellTooltipsParamBuilderByMechanic", 
    "getVehicleDescriptorWithoutMechanic", 
    "getVehicleShotSpeedByFactors", 
    "hasVehicleDescrMechanic", 
    "makeShellTooltip", 
    "round_py2_style_int", 
    "stripColorTagDescrTags", 
    "text_styles", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.ASTERISK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

*

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_Artefact__archetype", 
    "_Artefact__artefactFilter", 
    "_Artefact__tooltipSection", 
    "_Artefact__vehicleFilter", 
    "_exportParams", 
    "_getExportParamsDict", 
    "_groupName", 
    "_readBasicConfig", 
    "_readConfig", 
    "_readExportParams", 
    "_readWeight", 
    "_vehWeightFraction", 
    "_weight", 
    "archetype", 
    "checkCompatibilityWithActiveOther", 
    "checkCompatibilityWithComponents", 
    "checkCompatibilityWithOther", 
    "checkCompatibilityWithVehicle", 
    "compatibleNations", 
    "extraName", 
    "getVehicleFilter", 
    "groupName", 
    "icon", 
    "iconName", 
    "init", 
    "isAvatarEquipment", 
    "isImproved", 
    "kpi", 
    "price", 
    "removable", 
    "removeItem", 
    "showInShop", 
    "tooltipParams", 
    "tooltipSection", 
    "updatePrice", 
    "updateVehicleAttrFactorsForAspect", 
    "weightOnVehicle"
  ], 
  "bases": [
    "items.basic_item.BasicItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact._getExportParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exportTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact._readBasicConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.shared.tooltips.consumables_panel.Artefact._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.shared.tooltips.consumables_panel.Artefact._readExportParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact._readWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.archetype

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithActiveOther

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithOther

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.tooltips.consumables_panel.Artefact.compatibleNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.extraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.getVehicleFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.tooltips.consumables_panel.Artefact.groupName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.isAvatarEquipment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.tooltipParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.tooltipSection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.consumables_panel.Artefact.updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newPrice, showInShop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Artefact.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.tooltips.consumables_panel.Artefact.weightOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.tooltips.consumables_panel.BattleParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "AIMING_TIME", 
    "ALL", 
    "AMMO_BAY_HEALTH", 
    "ARMOR_DAMAGE_FIRST", 
    "ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_FIRST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_CONE_ANGLE", 
    "ARMOR_SPALLS_DAMAGE_ABSORPTION", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_FIRST", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_LAST", 
    "ARMOR_SPALLS_IMPACT_RADIUS", 
    "AUTORELOAD_TIME", 
    "AUTO_SHOOT_DISPERSION_PER_SHOT", 
    "AUTO_SHOOT_MAX_SHOT_DISPERSION_FACTOR", 
    "BATTLE_LENGTH", 
    "BK_MAX_SPEED", 
    "BONUS_CAPS_OVERRIDES", 
    "BURST_INTERVAL", 
    "CALIBER_TO_EXPLOSION_RADIUS", 
    "CHANGE_SHELL_TYPE", 
    "CHASSIS_DECALS", 
    "CHASSIS_HEALTH", 
    "CLIP_INTERVAL", 
    "CRYSTAL_REWARDS", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_RANDOMIZATION", 
    "DAMAGE_RANDOMIZATION_TYPE", 
    "DESTRUCTION_EFFECT", 
    "DEVICE_DAMAGE_FIRST", 
    "DEVICE_DAMAGE_LAST", 
    "DIRT_RELEASE_RATE", 
    "DISP_FACTOR_AFTER_SHOT", 
    "DISP_FACTOR_CHASSIS_MOVEMENT", 
    "DISP_FACTOR_CHASSIS_ROTATION", 
    "DISP_FACTOR_TURRET_ROTATION", 
    "DISP_FACTOR_WHILE_GUN_DAMAGED", 
    "DIVING_DESTRUCTION_DELAY", 
    "DYNAMIC", 
    "ENGINE_FIRE_FACTOR", 
    "ENGINE_HEALTH", 
    "ENGINE_POWER", 
    "ENGINE_SOUNDS", 
    "ENV_CHASSIS_DAMAGE", 
    "ENV_HULL_DAMAGE", 
    "ENV_MODULE_DAMAGE_CHANCE", 
    "ENV_TANKMAN_DAMAGE_CHANCE", 
    "EQUIPMENT_COOLDOWN", 
    "EXHAUST_EFFECTS", 
    "FAKE_MODIFIER", 
    "FORCED_RELOAD_TIME", 
    "FUEL_TANK_HEALTH", 
    "FULL_DESTRUCTION_EFFECT", 
    "FWD_FRICTION", 
    "FW_MAX_SPEED", 
    "GOLD_RESERVE_GAINS", 
    "GRAVITY_FACTOR", 
    "GUN_EFFECTS", 
    "GUN_HEALTH", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "GUN_ROTATION_SPEED", 
    "INVISIBILITY_FACTOR_AT_SHOT", 
    "INVISIBILITY_ON_MOVE", 
    "INVISIBILITY_ON_STILL", 
    "MAX_DIRT", 
    "MODE_CREDITS_FACTOR", 
    "NORMALIZATION_ANGLE", 
    "PIERCING_POWER_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_LAST", 
    "PIERCING_POWER_RANDOMIZATION", 
    "PIERCING_POWER_RANDOMIZATION_TYPE", 
    "POSTMORTEM_OVERRIDES", 
    "RADIO_DISTANCE", 
    "RELOAD_TIME", 
    "REPAIR_SPEED", 
    "RICOCHET_ANGLE", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "ROTATION_SPEED_ON_MOVE", 
    "ROTATION_SPEED_ON_STILL", 
    "SHELL_GRAVITY", 
    "SHELL_SPEED", 
    "SHELL_STUN", 
    "SHOT_DISPERSION_RADIUS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SIDE_FRICTION", 
    "SOUND_NOTIFICATIONS", 
    "STUN_FACTOR_ENGINE_POWER", 
    "STUN_FACTOR_MAX_SPEED", 
    "STUN_FACTOR_TURRET_TRAVERSE", 
    "STUN_FACTOR_VEHICLE_ROTATION_SPEED", 
    "SURVEYING_DEVICE_HEALTH", 
    "TURRET_PRESSURE_DAMAGE", 
    "TURRET_RAMMING_DAMAGE", 
    "TURRET_ROTATION_SPEED", 
    "TURRET_ROTATOR_HEALTH", 
    "TWIN_GUN_RELOAD_TIME", 
    "VEHICLE_AOI_RADIUS", 
    "VEHICLE_HEALTH", 
    "VEHICLE_PRESSURE_DAMAGE", 
    "VEHICLE_RAMMING_DAMAGE", 
    "VISION_MAX_RADIUS", 
    "VISION_MIN_RADIUS", 
    "VISION_RADIUS", 
    "VISION_TIME", 
    "VSE_MODIFIER"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.DAMAGE_INTERPOLATION_DIST_FIRST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction

### gui.shared.tooltips.consumables_panel.DAMAGE_INTERPOLATION_DIST_LAST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

500.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction

### gui.shared.tooltips.consumables_panel.Equipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_readBasicConfig", 
    "checkCompatibilityWithActiveEquipment", 
    "checkCompatibilityWithEquipment", 
    "clientSelector", 
    "cooldownSeconds", 
    "doesDependOnOptionalDevice", 
    "equipmentType", 
    "extraName", 
    "messagePostfix", 
    "offload", 
    "ownerPrefab", 
    "playerMessagesKey", 
    "repeatedStunDurationFactor", 
    "reuseCount", 
    "soundNotification", 
    "stunResistanceDuration", 
    "stunResistanceEffect", 
    "updateVehicleAttrFactorsForAspect", 
    "usagePrefab", 
    "usagePrefabEnemy"
  ], 
  "bases": [
    "items.artefacts.Artefact"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Equipment._readBasicConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Equipment.checkCompatibilityWithActiveEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Equipment.checkCompatibilityWithEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Equipment.doesDependOnOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Equipment.extraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Equipment.offload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inventoryCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.Equipment.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Social Features and Communication

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Controls and Input, Social Features and Communication

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Security and Validation, Vehicles

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Replays and Battle Recording

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, Missions and Objectives

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, Vehicles

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, Vehicles

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, Vehicles

### gui.shared.tooltips.consumables_panel.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Clans and Team Play, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Localization and Text, Resources and Configuration

### gui.shared.tooltips.consumables_panel.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Localization and Text, Resources and Configuration

### gui.shared.tooltips.consumables_panel.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Localization and Text

### gui.shared.tooltips.consumables_panel.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel.IShellParamsBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.IShellParamsBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellDescr, vDescr, gunSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.IShellParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.NO_DATA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

no data

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.R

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

**Additional Topics:** Equipment and Consumables, XML and Game Configuration, Resources and Configuration

### gui.shared.tooltips.consumables_panel.SHELL_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.ShellMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BUSTLE_FEED", 
    "LOW_CHARGE_SHOT", 
    "NOT_DEFINED", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Modes and Scenarios

### gui.shared.tooltips.consumables_panel.ShellMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellMode"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Modes and Scenarios

### gui.shared.tooltips.consumables_panel.ShellParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ShellParams__getShellDescriptor", 
    "_ShellParams__getShellType", 
    "_ShellParams__isModernHE", 
    "_extractRawParams", 
    "_getCompatible", 
    "avgDamage", 
    "avgDamagePerSecond", 
    "avgMutableDamage", 
    "avgPiercingPower", 
    "caliber", 
    "compatibles", 
    "criticalHitChance", 
    "damage", 
    "explosionRadius", 
    "getParamsDict", 
    "isBasic", 
    "maxShotDistance", 
    "normalizationAngle", 
    "penetrationLoss", 
    "piercingPower", 
    "piercingPowerTable", 
    "ricochetAngle", 
    "screensArmorMultiplier", 
    "shotSpeed", 
    "stunDurationList", 
    "stunMaxDuration", 
    "stunMinDuration"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.CompatibleParams"
  ]
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.ShellParams._ShellParams__getShellDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Python API and Object Model, XML and Game Configuration

### gui.shared.tooltips.consumables_panel.ShellParams._ShellParams__getShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.ShellParams._ShellParams__isModernHE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Modes and Scenarios

### gui.shared.tooltips.consumables_panel.ShellParams._extractRawParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.ShellParams._getCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.ShellParams.avgDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Damage and Destruction

### gui.shared.tooltips.consumables_panel.ShellParams.avgDamagePerSecond

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Damage and Destruction

### gui.shared.tooltips.consumables_panel.ShellParams.avgMutableDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Damage and Destruction

### gui.shared.tooltips.consumables_panel.ShellParams.avgPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Penetration and Ricochets

### gui.shared.tooltips.consumables_panel.ShellParams.caliber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.ShellParams.compatibles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.ShellParams.criticalHitChance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Damage and Destruction

### gui.shared.tooltips.consumables_panel.ShellParams.damage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Damage and Destruction

### gui.shared.tooltips.consumables_panel.ShellParams.explosionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Visual Effects

### gui.shared.tooltips.consumables_panel.ShellParams.getParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.ShellParams.isBasic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.ShellParams.maxShotDistance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.ShellParams.normalizationAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Penetration and Ricochets

### gui.shared.tooltips.consumables_panel.ShellParams.penetrationLoss

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Penetration and Ricochets

### gui.shared.tooltips.consumables_panel.ShellParams.piercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Penetration and Ricochets

### gui.shared.tooltips.consumables_panel.ShellParams.piercingPowerTable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Penetration and Ricochets

### gui.shared.tooltips.consumables_panel.ShellParams.ricochetAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Penetration and Ricochets

### gui.shared.tooltips.consumables_panel.ShellParams.screensArmorMultiplier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.ShellParams.shotSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Vehicle Physics and Movement

### gui.shared.tooltips.consumables_panel.ShellParams.stunDurationList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.ShellParams.stunMaxDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.ShellParams.stunMinDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.TOOLTIP_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{{HEADER}}{0:>s}{{/HEADER}}
/{{BODY}}{1:>s}{{/BODY}}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.TOOLTIP_NO_BODY_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{{HEADER}}{0:>s}{{/HEADER}}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.TankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.tooltips.consumables_panel.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel.TankSetupConstants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.tooltips.consumables_panel.TankSetupGroupsId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.tooltips.consumables_panel.TankSetupLayouts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.tooltips.consumables_panel.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.tooltips.consumables_panel._BustleFeedParamsBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDescriptors", 
    "_mechanic"
  ], 
  "bases": [
    "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._BustleFeedParamsBuilder._getDescriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._BustleFeedParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getBaseParams", 
    "_getDescriptors", 
    "_getExtendedParams", 
    "_getLabel", 
    "_mechanic", 
    "_sessionProvider", 
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.consumables_panel.IShellParamsBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getBaseParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellDescr, basicVDescr, specVDescr, footnotes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getDescriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getExtendedParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellDescr, basicVDescr, specVDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellDescr, vDescr, gunSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._FootnoteCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addDistanceNote", 
    "addNoDistanceNote", 
    "addNote", 
    "collectNotes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._FootnoteCollector.addDistanceNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minDist, maxDist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._FootnoteCollector"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._FootnoteCollector.addNoDistanceNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._FootnoteCollector"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._FootnoteCollector.addNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._FootnoteCollector"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._FootnoteCollector.collectNotes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._FootnoteCollector"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._LowChargeShotParamsBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDescriptors", 
    "_mechanic"
  ], 
  "bases": [
    "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._LowChargeShotParamsBuilder._getDescriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._LowChargeShotParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### gui.shared.tooltips.consumables_panel._ShellCalibrationParamsBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDescriptors", 
    "_mechanic"
  ], 
  "bases": [
    "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel._ShellCalibrationParamsBuilder._getDescriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._ShellCalibrationParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Python API and Object Model, XML and Game Configuration

### gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescriptors", 
    "_getExtendedParams", 
    "_mechanic"
  ], 
  "bases": [
    "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder._getDescriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Python API and Object Model, XML and Game Configuration

### gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder._getExtendedParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellDescr, basicVDescr, specVDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Localization and Text

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_appendDamage", 
    "_appendDamagePerSec", 
    "_appendExplosionRadius", 
    "_appendPiercingPower", 
    "_appendShotSpeed", 
    "_appendStunDuration", 
    "_lobbyContext", 
    "_sessionProvider", 
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.consumables_panel.IShellParamsBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, shellDescr, vDescr, shellParams, footnotes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Damage and Destruction

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendDamagePerSec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, shellDescr, vDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Damage and Destruction

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendExplosionRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, shellDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Visual Effects

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendPiercingPower

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, shellDescr, gunSettings, shellParams, footnotes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Penetration and Ricochets

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendShotSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, shellDescr, gunSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Vehicle Physics and Movement

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendStunDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, shellDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellDescr, vDescr, gunSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel._formatPairOfValues

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._formatPairOfValuesByTemplate

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._getCriticalHitChanceBlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (basicShellParams, specShellParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction

### gui.shared.tooltips.consumables_panel._getEquipmentTooltipContent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, modifiers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel._getNormalizationAngleBlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (basicShellParams, specShellParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Penetration and Ricochets

### gui.shared.tooltips.consumables_panel._getPenetrationLossBlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (basicShellParams, specShellParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Penetration and Ricochets

### gui.shared.tooltips.consumables_panel._getRicochetAngleBlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (basicShellParams, specShellParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Penetration and Ricochets

### gui.shared.tooltips.consumables_panel._getShellMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descriptor, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.applyBoundFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.buildEquipmentSlotTooltipTextBySlotInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.shared.tooltips.consumables_panel.getBustleFeedModifiedShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.getShellCalibrationShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.getShellDescriptors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellDescriptor, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Python API and Object Model, XML and Game Configuration

### gui.shared.tooltips.consumables_panel.getShellParamsSwitcherModifiedShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.getShellTooltipsParamBuilder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellMode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.getShellTooltipsParamBuilderByMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanic)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.getVehicleDescriptorWithoutMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDescr, mechanicToDrop)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles, Python API and Object Model, XML and Game Configuration

### gui.shared.tooltips.consumables_panel.getVehicleShotSpeedByFactors

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.shared.tooltips.consumables_panel.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.tooltips.consumables_panel.makeShellTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### gui.shared.tooltips.consumables_panel.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization

### gui.shared.tooltips.consumables_panel.stripColorTagDescrTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.shared.tooltips.consumables_panel.IShellParamsBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.IShellParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IShellParamsBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.ShellParams - **INHERITS** -> gui.shared.items_parameters.base_params.CompatibleParams (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.stunMaxDuration (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.caliber (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ShellParams._getCompatible (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ShellParams._ShellParams__getShellDescriptor (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ShellParams.getParamsDict (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.normalizationAngle (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.penetrationLoss (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.piercingPower (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.explosionRadius (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.avgDamagePerSecond (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ShellParams._extractRawParams (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.ricochetAngle (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.compatibles (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ShellParams._ShellParams__isModernHE (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.shotSpeed (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.criticalHitChance (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.isBasic (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.screensArmorMultiplier (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.stunDurationList (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.stunMinDuration (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.damage (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.piercingPowerTable (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.maxShotDistance (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ShellParams._ShellParams__getShellType (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.avgPiercingPower (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.avgDamage (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ShellParams.avgMutableDamage (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.Equipment - **INHERITS** -> items.artefacts.Artefact (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.Equipment - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Equipment.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Equipment.checkCompatibilityWithEquipment (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Equipment.doesDependOnOptionalDevice (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Equipment._readBasicConfig (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Equipment.extraName (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Equipment.offload (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Equipment.checkCompatibilityWithActiveEquipment (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.consumables_panel.ShellMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.ShellMode - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ShellMode._member_type_ (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._FootnoteCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._FootnoteCollector - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._FootnoteCollector.addNoDistanceNote (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._FootnoteCollector - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._FootnoteCollector.collectNotes (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._FootnoteCollector - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._FootnoteCollector.addNote (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._FootnoteCollector - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._FootnoteCollector.addDistanceNote (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder - **INHERITS** -> gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder._getDescriptors (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder._getExtendedParams (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder - **INHERITS** -> gui.shared.tooltips.consumables_panel.IShellParamsBuilder (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendDamage (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendExplosionRadius (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendShotSpeed (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendPiercingPower (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendStunDuration (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendDamagePerSec (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.shared.tooltips.consumables_panel._BustleFeedParamsBuilder - **INHERITS** -> gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._BustleFeedParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._BustleFeedParamsBuilder._getDescriptors (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.BattleParams - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder - **INHERITS** -> gui.shared.tooltips.consumables_panel.IShellParamsBuilder (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getDescriptors (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getExtendedParams (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getLabel (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getBaseParams (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._LowChargeShotParamsBuilder - **INHERITS** -> gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._LowChargeShotParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._LowChargeShotParamsBuilder._getDescriptors (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.TankSetupGroupsId - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.TankSetupLayouts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.update (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ShellCalibrationParamsBuilder - **INHERITS** -> gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._ShellCalibrationParamsBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel._ShellCalibrationParamsBuilder._getDescriptors (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **INHERITS** -> items.basic_item.BasicItem (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact.weightOnVehicle (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithActiveOther (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithVehicle (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact.compatibleNations (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact.getVehicleFilter (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithOther (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact.removeItem (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact.updatePrice (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.Artefact.archetype (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact._readConfig (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact._readWeight (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.Artefact.tooltipParams (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact._readExportParams (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact._readBasicConfig (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.Artefact.groupName (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact.init (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.Artefact.tooltipSection (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_PROPERTY** -> gui.shared.tooltips.consumables_panel.Artefact.isAvatarEquipment (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithComponents (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact.extraName (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.Artefact._getExportParamsDict (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.SHELL_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.tooltips.consumables_panel.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.TankSetupConstants - **DECLARES_METHOD** -> gui.shared.tooltips.consumables_panel.TankSetupConstants._initialize (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)