# gui.impl.lobby.dog_tags.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dog_tags.states
- **Objects:** 158
- **Updated:** 2026-12-02 11:11:54

## Objects

### gui.impl.lobby.dog_tags.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dog_tags/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "AnimatedDogTagState", 
    "AnimatedDogTagsView", 
    "DogTagConfirmState", 
    "DogTagState", 
    "DogTagsAccountHelper", 
    "DogTagsView", 
    "GuiImplViewLobbyState", 
    "IGuiLoader", 
    "LobbyState", 
    "LobbyStateDescription", 
    "R", 
    "ScopeTemplates", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "TopScopeTopLayerState", 
    "TransitionType", 
    "ViewKey", 
    "WeakMethodProxy", 
    "backport", 
    "dependency", 
    "getLobbyStateMachine", 
    "registerStates", 
    "registerTransitions", 
    "showDogTagCustomizationConfirmDialog", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_AnimatedDogTagsView__initBackgroundId", 
    "_AnimatedDogTagsView__initEngravingId", 
    "_AnimatedDogTagsView__onClose", 
    "_AnimatedDogTagsView__onDogTagDataChanged", 
    "_AnimatedDogTagsView__onEquip", 
    "_AnimatedDogTagsView__onGoToAchievement", 
    "_AnimatedDogTagsView__onHideNewBubble", 
    "_AnimatedDogTagsView__onInfoButtonClicked", 
    "_AnimatedDogTagsView__onOnboardingCloseClick", 
    "_AnimatedDogTagsView__onPlayVideo", 
    "_AnimatedDogTagsView__onServerSettingsChange", 
    "_AnimatedDogTagsView__uiLogger", 
    "_AnimatedDogTagsView__update", 
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_composer", 
    "_dogTagsHelper", 
    "_finalize", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "_webCtrl", 
    "createToolTipContent", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onDogTagDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onGoToAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onHideNewBubble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onInfoButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onOnboardingCloseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onPlayVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.AnimatedDogTagsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.AnimatedDogTagsView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagConfirmState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_DogTagConfirmState__equipDogTag", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagConfirmState._DogTagConfirmState__equipDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (selectedBackground, selectedEngraving)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagConfirmState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagConfirmState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagConfirmState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagConfirmState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagConfirmState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagConfirmState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagConfirmState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_DogTagState__uiLoader", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_dogTagConfirm", 
    "_getViewLoadCtx", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions", 
    "selectedBackground", 
    "selectedEngraving"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagState._dogTagConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagState.selectedBackground

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagState.selectedEngraving

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_DogTags__handleResetNotifications", 
    "_DogTags__handleSynchNotifications", 
    "_DogTags__onGetCacheResponse", 
    "_DogTags__onUpdatePlayerDTCmdResponseReceived", 
    "_makeDisplayableDT", 
    "equipDT", 
    "getCache", 
    "getComponentProgress", 
    "getDisplayableDT", 
    "getDisplayableDTForComponents", 
    "getDogTagComponentForAccount", 
    "getSkillData", 
    "getUnlockedComps", 
    "getUnseenComps", 
    "getUnseenCoupledComps", 
    "getUnseenCustomizableComps", 
    "isSynchronized", 
    "lockComponentsDev", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "setProgressDev", 
    "synchronize", 
    "unlockAllComponentsDev", 
    "unlockComponentsDev", 
    "updatePlayerDT", 
    "updateSetting", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper._DogTags__handleResetNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper._DogTags__handleSynchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTagsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper._DogTags__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper._DogTags__onUpdatePlayerDTCmdResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper._makeDisplayableDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (clanProfile, playerDT)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.equipDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (background, engraving)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getComponentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getDisplayableDT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getDisplayableDTForComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getDogTagComponentForAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getSkillData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getUnlockedComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getUnseenComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getUnseenCoupledComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getUnseenCustomizableComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.isSynchronized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.lockComponentsDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.setProgressDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.unlockAllComponentsDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.unlockComponentsDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.updatePlayerDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backgroundId, engravingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.updateSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showVictimsDogTag, showDogTagToKiller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.states.DogTagsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_DogTagsView__getComponentTabIdx", 
    "_DogTagsView__getSelectedTabIdx", 
    "_DogTagsView__isAnimatedDogTagEquipped", 
    "_DogTagsView__onBack", 
    "_DogTagsView__onDogTagDataChanged", 
    "_DogTagsView__onEquip", 
    "_DogTagsView__onInfoButtonClicked", 
    "_DogTagsView__onNewComponentHover", 
    "_DogTagsView__onOnboardingCloseClick", 
    "_DogTagsView__onPlayVideo", 
    "_DogTagsView__onServerSettingsChange", 
    "_DogTagsView__onTabSelected", 
    "_DogTagsView__onUpdateSelectedDT", 
    "_DogTagsView__switchTab", 
    "_DogTagsView__update", 
    "_DogTagsView__updateNotificationCounters", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_markComponentAsViewed", 
    "_onLoading", 
    "_soundsOnExit", 
    "_webCtrl", 
    "createToolTipContent", 
    "getCurrentDogTag", 
    "highlightComponent", 
    "lobbyContext", 
    "selectedBackground", 
    "selectedEngraving", 
    "setSelectedToEquippedDogTag", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__getComponentTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__getSelectedTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (highlightedComponentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__isAnimatedDogTagEquipped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onDogTagDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onInfoButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onNewComponentHover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onOnboardingCloseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onPlayVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onTabSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onUpdateSelectedDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__switchTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newTab)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__updateNotificationCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.dog_tags.states.DogTagsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._markComponentAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

### gui.impl.lobby.dog_tags.states.DogTagsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView._soundsOnExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView.getCurrentDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView.highlightComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, highlightedComponentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

### gui.impl.lobby.dog_tags.states.DogTagsView.selectedBackground

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView.selectedEngraving

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView.setSelectedToEquippedDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.DogTagsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.DogTagsView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.dog_tags.states.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.dog_tags.states.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dog_tags.states.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dog_tags.states.LobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dog_tags.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dog_tags.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dog_tags.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.LobbyStateDescription"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.dog_tags.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.SubScopeTopLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.SubScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.SubScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.SubScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.SubScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.SubScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.SubScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.TopScopeTopLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.TopScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.TopScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.TopScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.TransitionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.TransitionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.states.TransitionType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.states.showDogTagCustomizationConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.dog_tags.states.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.states.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.dog_tags.states.SubScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.SubScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.TopScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.TopScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._soundsOnExit (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onPlayVideo (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.DogTagsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__switchTab (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onEquip (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.DogTagsView.selectedBackground (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__updateNotificationCounters (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._markComponentAsViewed (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onBack (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__getSelectedTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onNewComponentHover (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onUpdateSelectedDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onInfoButtonClicked (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onDogTagDataChanged (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.DogTagsView.selectedEngraving (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView.highlightComponent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView.setSelectedToEquippedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onTabSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__isAnimatedDogTagEquipped (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__getComponentTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView.getCurrentDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsView._DogTagsView__onOnboardingCloseClick (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.unlockComponentsDev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper._DogTags__handleSynchNotifications (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.isSynchronized (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.setAccount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.updateSetting (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.setProgressDev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getDisplayableDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper._DogTags__onGetCacheResponse (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper._DogTags__handleResetNotifications (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getCache (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getUnlockedComps (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getUnseenCustomizableComps (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.unlockAllComponentsDev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.equipDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getDisplayableDTForComponents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getDogTagComponentForAccount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.updateSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper._DogTags__onUpdatePlayerDTCmdResponseReceived (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.synchronize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.updatePlayerDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getUnseenComps (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getSkillData (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getComponentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper._makeDisplayableDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.getUnseenCoupledComps (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagsAccountHelper.lockComponentsDev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.TransitionType - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.TransitionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagConfirmState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.DogTagConfirmState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagConfirmState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagConfirmState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagConfirmState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagConfirmState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagConfirmState._DogTagConfirmState__equipDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagConfirmState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagConfirmState._onEntered (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onHideNewBubble (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._getEvents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onGoToAchievement (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onEquip (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onOnboardingCloseClick (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onDogTagDataChanged (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onClose (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onInfoButtonClicked (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.AnimatedDogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.AnimatedDogTagsView._AnimatedDogTagsView__onPlayVideo (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.DogTagState - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.DogTagState.selectedEngraving (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.DogTagState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagState - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.DogTagState.selectedBackground (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.DogTagState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagState._dogTagConfirm (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagState.registerStates (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.DogTagState - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.DogTagState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.states.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.dog_tags.states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.dog_tags.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)