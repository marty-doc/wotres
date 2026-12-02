# grinch_progression.gui.impl.lobby.views.game_board

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch_progression.gui.impl.lobby.views.game_board
- **Objects:** 350
- **Updated:** 2026-12-02 11:00:37

## Objects

### grinch_progression.gui.impl.lobby.views.game_board

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "ABILITY_COMMANDS", 
    "AbilityModel", 
    "AbilityTooltipView", 
    "Array", 
    "ChaptersTooltipView", 
    "ClientSelectableCameraObject", 
    "EventInfoModel", 
    "GAME_BOARD_SOUND_SPACE", 
    "GameBoardView", 
    "GameBoardViewModel", 
    "GameBoardWindow", 
    "HintsHelper", 
    "IEventsCache", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "IHangarSpace", 
    "IItemsCache", 
    "ISettingsCore", 
    "Notifiable", 
    "R", 
    "RewardRarity", 
    "RewardState", 
    "RewardsModel", 
    "SimpleNotifier", 
    "TankCardModel", 
    "Vehicle", 
    "VehicleRoleStr", 
    "VehicleStates", 
    "ViewComponent", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "_AMMO_COUNT", 
    "_AMMO_START_IDX", 
    "_EQUIPMENT_COUNT", 
    "_EQUIPMENT_START_IDX", 
    "_INVALID_STEP_ID", 
    "_TANK_NAME_TO_VEH_ROLE", 
    "_TANK_ORDER", 
    "_TANK_ORDER_LOOKUP", 
    "_TOTAL_PANEL_SLOTS", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "areAllQuestsCompleted", 
    "args2params", 
    "dependency", 
    "events", 
    "g_clientUpdateManager", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_prbCtrlEvents", 
    "getAvailableForClaimingSteps", 
    "getCompletedQuests", 
    "getCurrentVehicle", 
    "getDailyModifiersQuest", 
    "getGrinchUIDataPacker", 
    "getReadableKey", 
    "getSpecialQuestQuests", 
    "getTankRoleStr", 
    "getWeekendQuests", 
    "logging", 
    "setCompletedQuests", 
    "setCurrentVehicle", 
    "showGameBoardProgressionInfoView", 
    "showLobbyMenu", 
    "showModeSelectorWindow", 
    "time_utils", 
    "typing", 
    "updateRewardBonuses", 
    "vehicleRoleStrToModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getDebuffDuration", 
    "getDescription", 
    "getDuration", 
    "getIntCD", 
    "getKeyString", 
    "getPosition", 
    "getRadius", 
    "getResourceKey", 
    "getRole", 
    "setDebuffDuration", 
    "setDescription", 
    "setDuration", 
    "setIntCD", 
    "setKeyString", 
    "setPosition", 
    "setRadius", 
    "setResourceKey", 
    "setRole"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getDebuffDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getKeyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getResourceKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setDebuffDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setKeyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setResourceKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Controls and Input

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getDailyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getTillTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getWeeklyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel.getDailyProgressResetTimeDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GAME_BOARD_SOUND_SPACE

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "_initialize", 
    "getEventEndDate", 
    "getEventStartDate", 
    "getHintState", 
    "getIsHintVisible", 
    "getIsLastDay", 
    "getIsTabSwitching", 
    "getMaxPoints", 
    "getMissionRefreshTime", 
    "getMissions", 
    "getMissionsType", 
    "getPoints", 
    "getPrevPoints", 
    "getRewards", 
    "getRewardsType", 
    "getSelectedVehicleIntCD", 
    "getTankCards", 
    "getTankCardsType", 
    "getTankProgression", 
    "onChangeTank", 
    "onClaimReward", 
    "onClose", 
    "onCompletedMissionShown", 
    "onOpenLobbyMenu", 
    "onSetHeaderFooterVisibility", 
    "onShowGameBoardInfo", 
    "onViewLoaded", 
    "setEventEndDate", 
    "setEventStartDate", 
    "setHintState", 
    "setIsHintVisible", 
    "setIsLastDay", 
    "setIsTabSwitching", 
    "setMaxPoints", 
    "setMissionRefreshTime", 
    "setMissions", 
    "setPoints", 
    "setPrevPoints", 
    "setRewards", 
    "setSelectedVehicleIntCD", 
    "setTankCards", 
    "setTankProgression"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getEventEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getEventStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getHintState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getIsHintVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getIsLastDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getIsTabSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMaxPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMissionRefreshTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMissionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getSelectedVehicleIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getTankCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getTankCardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getTankProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setEventEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setEventStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setHintState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setIsHintVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setIsLastDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setIsTabSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setMaxPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setMissionRefreshTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setSelectedVehicleIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setTankCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setTankProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Events and Handlers, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### grinch_progression.gui.impl.lobby.views.game_board.RewardRarity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMMON", 
    "EPIC", 
    "RARE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardRarity._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardRarity"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AVAILABLE", 
    "CLAIMED", 
    "NOTAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardState"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getAmount", 
    "getDescription", 
    "getIconName", 
    "getId", 
    "getName", 
    "getPrice", 
    "getRarity", 
    "getState", 
    "getStep", 
    "setAmount", 
    "setDescription", 
    "setIconName", 
    "setId", 
    "setName", 
    "setPrice", 
    "setRarity", 
    "setState", 
    "setStep"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles, Vehicle Physics and Movement

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Turrets and Guns, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Turrets and Guns, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Turrets and Guns, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.VehicleRoleStr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ASSAULT", 
    "CARRIER", 
    "SUPPORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.game_board._AMMO_START_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board._EQUIPMENT_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board._TOTAL_PANEL_SLOTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### grinch_progression.gui.impl.lobby.views.game_board._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.getAvailableForClaimingSteps

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (activeChaptersConfig, progression, tokensCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.getSpecialQuestQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.getTankRoleStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.game_board.setCompletedQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (newSettings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.game_board.showLobbyMenu

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- grinch_progression.gui.impl.lobby.views.game_board.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.SimpleNotifier - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.clearStorages (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.isReady (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.revertSettings (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.applySetting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.fini (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.applyStorages (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.interfaceScale (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.packSettings (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.isSettingChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.serverSettings (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.init (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.previewSetting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.getSetting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.getApplyMethod (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.storages (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.options (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.applySettings (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.confirmChanges (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getDateTimeString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel.getTimerMsg (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getTillTimeString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getStatus (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setRarity (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setIconName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getRarity (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getIconName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setAmount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getAmount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getStep (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setStep (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardsModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardRarity - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.RewardRarity - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardRarity._member_type_ (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onClosed (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onMinimize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.center (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.area (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.move (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.cascade (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.windowModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onDecoratorReady (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.setEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._finalize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._initChildren (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._prepareChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.dependencies (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.getChildByPosId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._setChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._registerChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._constructChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.prepare (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._prepareChildren (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._removeChildren (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._getChildComponents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._unregisterChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._getRoot (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.dependents (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._getChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.isEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setTankCards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setIsLastDay (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setTankProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setHintState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMaxPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getTankCardsType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setIsTabSwitching (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setRewards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setEventEndDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setSelectedVehicleIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setPrevPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getEventEndDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setIsHintVisible (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getTankCards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getRewardsType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getEventStartDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getPrevPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getIsHintVisible (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setEventStartDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getRewards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getIsTabSwitching (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setMissionRefreshTime (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getSelectedVehicleIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMissionsType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getTankProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getIsLastDay (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMissionRefreshTime (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getHintState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setMaxPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.VehicleRoleStr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.game_board.RewardState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.RewardState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.RewardState._member_type_ (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.state (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.setState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.dailyQuests (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getGroups (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.prefetcher (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.fini (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getActiveQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAllQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.questsProgress (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getCompensation (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getBattleQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.isStarted (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getCurrentEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.start (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getPremiumQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getMotiveQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getDailyQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.waitForSync (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.stop (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getActionEntities (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getRankedQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.init (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAllEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getHiddenQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestByID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAffectedAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getProgressiveReward (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getRentAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getEconomicsAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getActions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.update (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getPersonalMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getItemAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getBoosterAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getFutureEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setKeyString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setResourceKey (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getDebuffDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setRadius (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setRole (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setPosition (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getRole (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getPosition (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getRadius (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getKeyString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getResourceKey (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setDebuffDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeDescr (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoReturn (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasTurrets (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._calcSellPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.roleLabel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.radio (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRentPromotion (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.lastCrew (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._getShortInfo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isGroupReady (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isLocked (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getExtraIconInfo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.roleActions (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.consumables (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentalIsActive (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.searchableShortUserName (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.settings (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.gun (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.initCrew (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRestoreAvailable (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAnchors (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__createModules (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.clanLock (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.optDevices (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.postProgression (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.installPostProgressionItem (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPostProgressionExists (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isWheeledTech (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tags (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._buildCrew (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.searchableUserName (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSelected (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPostProgressionActive (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayRent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getNewC11nItems (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasNationGroup (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.miscAttrs (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setOutfits (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEvent (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getOutfitComponent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPurchased (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoRepair (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.chassis (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoLoadFull (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeBigIconResource (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.bonuses (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._compare (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTelecomRent (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.buyPrices (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isStorageHidden (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canSell (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tradeOffPrice (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isWotPlus (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.checkUndamagedState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.turret (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInBattle (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getGUIEmblemID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.lock (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCollectible (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.type (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.engine (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rotationGroupIdx (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInUnit (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconContour (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getPerfectCrew (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.battleBoosters (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.repairCost (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canNotBeSold (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setupLayouts (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getMechanics (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSeasonRent (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.discountPercentage (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEarnCrystals (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasConsumables (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAwaitingBattle (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._parserOptDevs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.roleActionsLabels (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isReadyToFight (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isScout (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRoleSlotExists (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.restorePrice (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getSimilarCrew (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFreeXpReserve (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasBonusCamo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeOfLockingArena (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rotationGroupNum (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewLocked (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.longUserName (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isXPToTman (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setCustomState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoEquipFull (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoEmpty (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasStyle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeUserName (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasBattleTurrets (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.currentSeasonRent (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.clearCustomState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentLeftTime (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayPurchase (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFavorite (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconSmall (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasLockMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isObserver (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRecentlyRestored (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasRentPackages (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.unlockedBy (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canTradeIn (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isExternalRent (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isBroken (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.maxRentDuration (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.crew (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRented (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoEquip (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSecret (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.ammoMinSize (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewHidden (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRestorePossible (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconUniqueLight (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.postProgressionAvailability (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.dailyXPFactor (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentCompensation (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getUnlocksDescr (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPremiumIGR (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.name (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTelecomDealOver (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.level (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canTradeOff (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasOptionalDevices (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getRentPackage (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPreviewAllowed (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoRentStyle (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPremium (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasLimitedRestore (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFreeExchange (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.groupIDs (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTelecom (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentExpiryTime (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentLeftBattles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isUnique (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTradeInAvailable (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasModulesToSelect (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.health (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setCustomOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.invID (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentalIsOver (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.ammoMaxSize (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentLeftWins (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRentable (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasShells (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._getDescriptor (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.createAppliedOutfits (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFullyElite (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.modules (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.outfits (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewWithSkills (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isDisabledForBuy (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconUnique (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.minRentDuration (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoFull (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getShopIcon (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoLoad (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.xp (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasDisclaimer (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInPrebattle (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCustomStateSet (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.clearPostProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.shells (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isDisabled (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayRestore (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRentAvailable (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewFull (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._mayPurchase (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAlive (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._parseCompDescr (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.compactDescr (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.battleAbilities (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isElite (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSpecial (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isUnrecoverable (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOutfitLocked (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.fuelTank (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.fullDescription (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentPackages (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.copyCrew (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getDisclaimerTag (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.crewIndices (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._sortByType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasCrew (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEquipmentLocked (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCustomState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.calcCrewBonuses (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.activeInNationGroup (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.modelState (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.role (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isModeHidden (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.minRentPrice (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRoleSlotActive (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.icon (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.userName (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.installPostProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.shortUserName (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentExpiryState (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getBonusCamo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRotationApplied (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.hintState (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.isHintVisible (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.hideHint (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.HintsHelper._HintsHelper__setState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.updateState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.getAnchorParams (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.isModelLoaded (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.removeVehicle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.visibilityMask (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.space (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.init (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.refreshSpace (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.destroy (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.isPremium (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.spaceInited (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.spaceID (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.spacePath (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.spaceLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.inited (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.videoCameraController (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updateVehicle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.game_board - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.game_board - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.game_board.VehicleStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.VehicleStates - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.VehicleStates._member_type_ (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.waitForSync (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.items (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.update (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.fini (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.init (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.onDisconnected (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView.viewModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board - **IMPORTS** -> adisp (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView.viewModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView._AbilityTooltipView__getAbilityData (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.cancelCallback (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.isOpened (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.rollback (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.show (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.isResumeLocked (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.snapshort (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.close (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.hide (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.getSuspendedWaiting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.resume (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.isSuspended (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.isVisible (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.suspend (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.getWaiting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting.getWaitingView (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Waiting._Waiting__getWaiting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__update (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView.createToolTipContent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView.viewModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateTanksCards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getKeyString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateRewards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onVehicleClientStateChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onCompletedMissionShown (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._unsubscribe (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onClaimReward (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView.onClaimReward (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getModiferValue (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._subscribe (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onOpenLobbyMenu (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onShowGameBoardInfo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView.destroy (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getEquipmentAbilityModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._finalize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onVehicleChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onViewLoaded (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getVehicleState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onClose (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._getEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__timerUpdate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__selectVehicle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._addRepeatableReward (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onDataUpdated (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getGunAbilityModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getTimer (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._getSortedVehicles (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__selectVehicleByCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getSeasonByChapterID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onChangeTank (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateIsLastDay (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onVehicleLockUpdated (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateHeader (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.selectMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.getEndDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.isAvailable (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.isFrozen (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.getStartDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.getConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.isEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getAbilitiesType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setResourceKey (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setRole (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setAbilities (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setBonusPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getRole (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getBonusPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setIsAllDailyMissionsCompleted (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setVehicleState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getAbilities (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getResourceKey (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getVehicleState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getIsAllDailyMissionsCompleted (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.Notifiable - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Notifiable.startNotification (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Notifiable - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Notifiable.addNotificators (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Notifiable - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Notifiable.clearNotification (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Notifiable - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Notifiable.stopNotification (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Notifiable - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Notifiable.addNotificator (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.invalidate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.addMap (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.addReal (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.addResource (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.setBool (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.addBool (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.addViewModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.addArray (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.setReal (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.setMap (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.setString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.setViewModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.addString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.addNumber (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.setResource (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.setNumber (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.transaction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.removeValues (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.remove (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.getValue (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array._gorg (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.setArray (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.game_board.Array.reserve (Runtime class dictionary)