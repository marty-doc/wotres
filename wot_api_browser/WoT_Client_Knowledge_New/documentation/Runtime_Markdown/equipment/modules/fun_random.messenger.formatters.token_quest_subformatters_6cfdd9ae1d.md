# fun_random.messenger.formatters.token_quest_subformatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.messenger.formatters.token_quest_subformatters
- **Objects:** 90
- **Updated:** 2026-12-02 10:59:55

## Objects

### fun_random.messenger.formatters.token_quest_subformatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "AsyncTokenQuestsSubFormatter", 
    "Dict", 
    "FEP_CATEGORY", 
    "FEP_MODE_ITEMS_QUEST_ID", 
    "FEP_PROGRESSION_EXECUTOR_QUEST_ID", 
    "FunAssetPacksMixin", 
    "FunModeItemsQuestAsyncFormatter", 
    "FunProgressionRewardsAsyncFormatter", 
    "FunProgressionRewardsBaseFormatter", 
    "FunProgressionRewardsSyncFormatter", 
    "FunProgressionWatcher", 
    "FunRandomLootBoxFormatter", 
    "FunRandomLootBoxTypes", 
    "FunRandomProgressionStageMessageDecorator", 
    "LOOTBOX_TOKEN_PREFIX", 
    "List", 
    "MessageData", 
    "NotificationPriorityLevel", 
    "ONE_DAY", 
    "QuestAchievesFormatter", 
    "R", 
    "ServiceChannelFormatter", 
    "SyncTokenQuestsSubFormatter", 
    "TokenQuestsSubFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "g_settings", 
    "getProgressionInfoByExecutor", 
    "getRewardsForQuests", 
    "hasActiveProgression", 
    "text_styles", 
    "viewkeys", 
    "viewvalues"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.Dict"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FEP_CATEGORY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEPLootBoxes

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FEP_MODE_ITEMS_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_mode_items

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FEP_PROGRESSION_EXECUTOR_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_executor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FunModeItemsQuestAsyncFormatter__INFO_TEMPLATE", 
    "_format", 
    "_formatModeItemsSingleQuest", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._formatModeItemsSingleQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAchievesFormatter", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter", 
    "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter._getAchievesFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter"
}

**Additional Topics:** Progression and Economy, Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter"
}

**Additional Topics:** Progression and Economy, Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_FunProgressionRewardsBaseFormatter__INFO_TEMPLATE", 
    "_FunProgressionRewardsBaseFormatter__PROGRESSION_STAGE_TEMPLATE", 
    "_FunProgressionRewardsBaseFormatter__RES_SHORTCUT", 
    "_format", 
    "_formatProgressionCompletion", 
    "_formatSingleQuestCompletion", 
    "_getAchievesFormatter", 
    "_isQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._FunProgressionRewardsBaseFormatter__RES_SHORTCUT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
}

**Additional Topics:** Progression and Economy, XML and Game Configuration, Controls and Input, Missions and Objectives

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._formatProgressionCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression, rewardsFmt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._formatSingleQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._getAchievesFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAchievesFormatter", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter", 
    "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter._getAchievesFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter"
}

**Additional Topics:** Progression and Economy, Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter"
}

**Additional Topics:** Progression and Economy, Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_processTokens", 
    "_sortTokenFunc", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter._sortTokenFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "LEGENDARY", 
    "ORDERED", 
    "ORDINARY", 
    "RARE", 
    "UNUSUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FunRandomProgressionStageMessageDecorator__updateButtons", 
    "_FunRandomProgressionStageMessageDecorator__updateProgression", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Python API and Object Model, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.LOOTBOX_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBox:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.List"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.messenger.formatters.token_quest_subformatters.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Missions and Objectives

### fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel"
}

**Additional Topics:** Social Features and Communication, Missions and Objectives

### fun_random.messenger.formatters.token_quest_subformatters.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_QuestAchievesFormatter__extractBadges", 
    "_QuestAchievesFormatter__extractPets", 
    "_QuestAchievesFormatter__goodiesCache", 
    "_QuestAchievesFormatter__lobbyContext", 
    "_QuestAchievesFormatter__lootboxSystem", 
    "_QuestAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_c11nService", 
    "_extractAchievements", 
    "_itemsCache", 
    "_processDogTags", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processDogTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dogTags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processLootBoxToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.R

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

**Additional Topics:** XML and Game Configuration, Missions and Objectives, Resources and Configuration, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter._getGuiSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDossierPopUps", 
    "getPopUps", 
    "getQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter._getDossierPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierData, popUpRecords)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.getProgressionInfoByExecutor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (executorQuestID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.getRewardsForQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message, questIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.hasActiveProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.token_quest_subformatters.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

## Relationships

- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.List - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.List._gorg (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter._getDossierPopUps (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateButtons (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._make (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateProgression (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator.clear (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._isQuestOfThisGroup (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._format (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._formatModeItemsSingleQuest (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._isQuestOfThisGroup (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._getAchievesFormatter (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._formatProgressionCompletion (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._format (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._formatSingleQuestCompletion (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._FunProgressionRewardsBaseFormatter__RES_SHORTCUT (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter - **INHERITS** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter._getAchievesFormatter (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter.getFormattedAchieves (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter._sortTokenFunc (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter._processTokens (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- fun_random.messenger.formatters.token_quest_subformatters.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.Dict - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.Dict._gorg (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter - **INHERITS** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter._getAchievesFormatter (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_PROPERTY** -> fun_random.messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- fun_random.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> fun_random.messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_PROPERTY** -> fun_random.messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)