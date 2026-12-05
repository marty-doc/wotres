# BigWorld Model Editor — project snapshot

Target platform: Windows, Python 2.7.18 compatibility, with Python 3 support where practical.

## Run

```bat
run_editor.bat
```

The launcher prefers C:\\Python27\\python.exe when present, otherwise it uses python from PATH. Tkinter is required. The 3D viewport additionally requires PyOpenGL and pyopengltk.

## Format-specific workers

The GUI background task manager now routes resource operations through subprocess workers in includes/:

- model_worker.py — .model PackedSection resources.
- visual_processed_worker.py — .visual_processed PackedSection resources.
- primitives_processed_worker.py — .primitives_processed BinSection container, vertex/index streams and unknown section preservation.
- worker_dispatcher.py — selects a worker by extension (or the resource_extension field in typed JSON).
- task_orchestrator.py — queues work and returns results to the Tk main thread; workers do not write to the GUI log.

The PackedSection workers decode to typed JSON. Unknown values are marked type: unknown, retain their numeric type ID and original bytes, and are not assigned guessed editors. Unmodified unknown values are written back from their original bytes. If the user changes an unknown value, the worker writes the entered text as UTF-8 and returns a warning that the binary meaning is unknown.

The primitives worker currently decodes observed index/vertex layouts and retains each original section payload. Its current encoder performs a lossless container round-trip; it does not yet serialize edits to vertex/index arrays back into binary. This limitation is returned as a warning.

## Assistant orchestrator

includes/orchestrator/editor_assistant.py provides a deterministic assistant foundation: resource classification, analysis planning, worker invocation, same-stem dependency candidates and confirmation checks for write operations. It does not call an LLM or make autonomous edits. A local-model or OpenAI API adapter should be added only after the worker contracts and UI integration are stable.

## Safety and current status

This repository is a development project, not a claim that every format or every generated asset is game-ready. Workers run outside the Tk event loop. Original input files are not selected as default output paths. Keep separate working copies and verify generated resources in the target game client before using them.

The .model and .visual_processed files observed in the supplied World of Tanks samples are binary PackedSection resources. XML is a readable interchange/source representation in some tools and workflows; it must not be assumed that every file with a .model extension is plain XML. The .primitives_processed format is a separate BinSection container and must not be passed to a PackedSection decoder.

Python 3 syntax checks and sample round-trip tests have been performed during development. Python 2.7.18 runtime testing still needs to be performed on the target Windows installation.

## Repository hygiene

Python bytecode caches are excluded by .gitignore. Do not commit __pycache__, *.pyc, runtime logs or the editor's TEMP/ directory.

## BigWorld AI Assistant

A separate, optional AI assistant is available from the upper-right controls of the main GUI:

- **Start AI / Stop AI** controls the assistant independently of the editor.
- **Local** uses Ollama on the local machine.
- **Local + Internet** enables the local provider and an OpenAI-compatible Internet provider. Choose the provider per message in the assistant window.

The assistant retrieves relevant readable project files and documentation for each question. It is read-only: it does not execute project code and does not modify or delete resources. Binary resource files are not uploaded automatically. The project scope is limited to BigWorld/Core model and resource formats.

Setup, environment variables, privacy behavior and provider configuration are documented in [docs/AI_ASSISTANT.md](docs/AI_ASSISTANT.md).

## Tests

Run the worker and AI smoke tests with the same Python interpreter used by the editor:

```bat
C:\Python27\python.exe tests\\worker_smoke.py
C:\Python27\python.exe tests\\ai_smoke.py
```

## Archived experiments

The superseded standalone PackedSection XML converter has been moved to `tools/legacy/` for historical comparison. It is not used by the GUI and should not be used to rewrite original resources. Current resource operations use the format-specific workers in `includes/`.
