# holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds
- **Objects:** 71
- **Updated:** 2026-12-02 11:18:29

## Objects

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/battle_control/controllers/sound_ctrls/holiday_ops_battle_sounds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "HO_SOUND_REMAPPING", 
    "HolidayOpsSoundController", 
    "IHolidayOpsController", 
    "SoundPlayersBattleController", 
    "WWISE", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HO_SOUND_REMAPPING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

holidayOps

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HolidayOpsSoundController__hoController", 
    "_initializeSoundPlayers", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController._initializeSoundPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Animation, Battle Logic, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Animation, Battle Logic, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Battle Logic, Entities and Components

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SoundPlayersBattleController__destroyPlayers", 
    "_initializeSoundPlayers", 
    "_startPlayers", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController._initializeSoundPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController._startPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController.getControllerID (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController.startControl (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController._startPlayers (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController.stopControl (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController._initializeSoundPlayers (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController.stopControl (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController.startControl (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController._initializeSoundPlayers (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds - **IMPORTS** -> WWISE (Runtime module namespace reference)