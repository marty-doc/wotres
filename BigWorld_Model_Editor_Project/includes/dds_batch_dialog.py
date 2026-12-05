# -*- coding: utf-8 -*-
"""Safe, asynchronous batch DDS optimization dialog (Python 2.7 / 3.x)."""
from __future__ import print_function

import os
import sys
import json
import time
import threading
import logging

try:
    import Queue as queue
except ImportError:
    import queue

try:
    import Tkinter as tk
    import tkFileDialog as filedialog
    import tkMessageBox as messagebox
    import ttk
except ImportError:
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

from includes.worker_dispatcher import dispatch


def collect_dds_files(source_dir):
    """Return sorted DDS paths below source_dir, excluding reparse/symlink dirs."""
    result = []
    for root, dirs, files in os.walk(source_dir):
        dirs[:] = [name for name in dirs
                   if not os.path.islink(os.path.join(root, name))]
        for name in files:
            full_path = os.path.join(root, name)
            if name.lower().endswith(".dds") and not os.path.islink(full_path):
                result.append(full_path)
    result.sort(key=lambda value: value.lower())
    return result


def validate_folder_pair(source_dir, output_dir):
    if not source_dir or not output_dir:
        raise ValueError("Select both source and output folders.")
    source = os.path.normcase(os.path.realpath(os.path.abspath(source_dir)))
    output = os.path.normcase(os.path.realpath(os.path.abspath(output_dir)))
    if not os.path.isdir(source):
        raise ValueError("Select an existing source folder.")
    if source == output:
        raise ValueError("Output folder must differ from the source folder.")
    try:
        common = os.path.commonpath([source, output])
    except (AttributeError, ValueError):
        # Python 2.7 compatibility and different Windows drive roots.
        common = os.path.commonprefix([source.rstrip(os.sep) + os.sep,
                                       output.rstrip(os.sep) + os.sep])
        if common and not common.endswith(os.sep):
            common = os.path.dirname(common)
    if common == source or common == output:
        raise ValueError("Source and output folders must not contain one another.")
    return source, output


def output_path_for(source_dir, output_dir, source_path):
    relative = os.path.relpath(source_path, source_dir)
    return os.path.join(output_dir, relative)


def _safe_text(value):
    if value is None:
        return ""
    try:
        if sys.version_info[0] < 3 and isinstance(value, unicode):
            return value.encode("utf-8")
    except NameError:
        pass
    if not isinstance(value, str):
        value = str(value)
    if sys.version_info[0] < 3:
        return value
    return value


class DDSBatchOptimizerDialog(tk.Toplevel):
    """Preview first, then optimize into a separate tree without source writes."""

    def __init__(self, master, includes_dir, logger=None):
        tk.Toplevel.__init__(self, master)
        self.title("DDS Batch Optimization")
        self.geometry("900x590")
        self.minsize(760, 480)
        self.includes_dir = includes_dir
        self.logger = logger or logging.getLogger("BigWorldModelEditor")
        self.events = queue.Queue()
        self.busy = False
        self.rows = []
        self.preview_profile = None
        self._closing = False

        self.source_var = tk.StringVar()
        self.output_var = tk.StringVar()
        self.profile_var = tk.StringVar()
        self.profile_var.set("Medium")
        self.status_var = tk.StringVar()
        self.status_var.set("Choose source and output folders, then analyze.")
        self.progress_var = tk.DoubleVar()
        self._build_ui()
        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self.after(100, self._poll_events)

    def _build_ui(self):
        folders = ttk.LabelFrame(self, text="Folders", padding=6)
        folders.pack(fill=tk.X, padx=8, pady=6)
        ttk.Label(folders, text="Source").grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Entry(folders, textvariable=self.source_var).grid(
            row=0, column=1, sticky=tk.EW, padx=5, pady=2)
        ttk.Button(folders, text="Browse...", command=self._browse_source).grid(
            row=0, column=2, pady=2)
        ttk.Label(folders, text="Output").grid(row=1, column=0, sticky=tk.W, pady=2)
        ttk.Entry(folders, textvariable=self.output_var).grid(
            row=1, column=1, sticky=tk.EW, padx=5, pady=2)
        ttk.Button(folders, text="Browse...", command=self._browse_output).grid(
            row=1, column=2, pady=2)
        folders.columnconfigure(1, weight=1)

        settings = ttk.Frame(self)
        settings.pack(fill=tk.X, padx=8, pady=(0, 5))
        ttk.Label(settings, text="Profile").pack(side=tk.LEFT)
        self.profile_combo = ttk.Combobox(
            settings, textvariable=self.profile_var,
            values=("Small", "Medium", "Large"), state="readonly", width=12)
        self.profile_combo.pack(side=tk.LEFT, padx=6)
        self.analyze_button = ttk.Button(
            settings, text="Analyze", command=self._start_analyze)
        self.analyze_button.pack(side=tk.LEFT, padx=4)
        self.optimize_button = ttk.Button(
            settings, text="Optimize", command=self._start_optimize, state=tk.DISABLED)
        self.optimize_button.pack(side=tk.LEFT, padx=4)

        table_frame = ttk.Frame(self)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=8, pady=4)
        columns = ("role", "dimensions", "format", "state", "result")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="tree headings")
        self.tree.heading("#0", text="Texture")
        self.tree.heading("role", text="Role")
        self.tree.heading("dimensions", text="Dimensions")
        self.tree.heading("format", text="Format")
        self.tree.heading("state", text="Status")
        self.tree.heading("result", text="Result / Notes")
        self.tree.column("#0", width=230, minwidth=150)
        self.tree.column("role", width=65, anchor=tk.CENTER)
        self.tree.column("dimensions", width=100, anchor=tk.CENTER)
        self.tree.column("format", width=100, anchor=tk.CENTER)
        self.tree.column("state", width=90, anchor=tk.CENTER)
        self.tree.column("result", width=230)
        scroll = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.progress = ttk.Progressbar(
            self, variable=self.progress_var, maximum=100, mode="determinate")
        self.progress.pack(fill=tk.X, padx=8, pady=(4, 2))
        ttk.Label(self, textvariable=self.status_var, anchor=tk.W).pack(
            fill=tk.X, padx=8, pady=(2, 4))
        footer = ttk.Frame(self)
        footer.pack(fill=tk.X, padx=8, pady=(0, 8))
        ttk.Button(footer, text="Close", command=self._on_close).pack(side=tk.RIGHT)

    def _browse_source(self):
        path = filedialog.askdirectory(parent=self, title="Select source folder")
        if path:
            self.source_var.set(path)
            if not self.output_var.get():
                self.output_var.set(path.rstrip(os.sep) + "_DDS_Optimized")

    def _browse_output(self):
        path = filedialog.askdirectory(parent=self, title="Select output folder")
        if path:
            self.output_var.set(path)

    def _set_busy(self, busy, status):
        self.busy = busy
        self.status_var.set(status)
        state = tk.DISABLED if busy else tk.NORMAL
        self.analyze_button.configure(state=state)
        self.profile_combo.configure(state="disabled" if busy else "readonly")
        can_optimize = (not busy and bool(self.rows) and
                        self.preview_profile == self.profile_var.get().lower())
        self.optimize_button.configure(
            state=tk.NORMAL if can_optimize else tk.DISABLED)

    def _start_analyze(self):
        if self.busy:
            return
        try:
            source, output = validate_folder_pair(
                self.source_var.get().strip(), self.output_var.get().strip())
            files = collect_dds_files(source)
            if not files:
                raise ValueError("No .dds files were found in the source folder.")
        except Exception as error:
            messagebox.showwarning("DDS Analysis", str(error), parent=self)
            return
        self.rows = []
        self.preview_profile = None
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.progress_var.set(0)
        self._set_busy(True, "Analyzing %d DDS files..." % len(files))
        thread = threading.Thread(
            target=self._analyze_thread,
            args=(source, output, files, self.profile_var.get().lower()))
        thread.daemon = True
        thread.start()

    def _analyze_thread(self, source, output, files, profile):
        rows = []
        total = len(files)
        for index, path in enumerate(files):
            self.events.put(("started", "analyze", index + 1, total, {
                "source": path, "relative": os.path.relpath(path, source),
                "role": "…", "dimensions": "Reading header",
                "format": "…", "status": "PROCESSING",
                "warnings": [], "error": None
            }))
            try:
                result = dispatch(
                    "analyze", path, includes_dir=self.includes_dir,
                    options={"profile": profile}, timeout_seconds=30)
                details = result.get("details") or {}
                plan = details.get("plan") or {}
                dimensions = "%s x %s" % (
                    plan.get("source_width", "?"), plan.get("source_height", "?"))
                reasons = plan.get("reasons") or result.get("warnings") or []
                row = {
                    "source": path,
                    "relative": os.path.relpath(path, source),
                    "destination": output_path_for(source, output, path),
                    "status": result.get("status", "ERROR"),
                    "role": plan.get("role", "UNKNOWN"),
                    "dimensions": dimensions,
                    "format": plan.get("source_format", "?"),
                    "plan": plan,
                    "details": details,
                    "warnings": reasons,
                    "error": result.get("error") or result.get("message")
                }
            except Exception as error:
                row = {"source": path, "relative": os.path.relpath(path, source),
                       "destination": output_path_for(source, output, path),
                       "status": "ERROR", "role": "UNKNOWN",
                       "dimensions": "?", "format": "?", "plan": {},
                       "details": {}, "warnings": [], "error": str(error)}
            rows.append(row)
            self.events.put(("progress", "analyze", index + 1, total, row))
        self.events.put(("done", "analyze", rows))

    def _start_optimize(self):
        if self.busy:
            return
        if not self.rows or self.preview_profile != self.profile_var.get().lower():
            messagebox.showwarning(
                "DDS Optimization", "Run Analyze again for the selected profile.", parent=self)
            return
        try:
            source, output = validate_folder_pair(
                self.source_var.get().strip(), self.output_var.get().strip())
            if not os.path.isdir(output):
                os.makedirs(output)
        except Exception as error:
            messagebox.showwarning("DDS Optimization", str(error), parent=self)
            return
        files = [dict(row) for row in self.rows]
        self.progress_var.set(0)
        self._set_busy(True, "Optimizing %d DDS files..." % len(files))
        thread = threading.Thread(
            target=self._optimize_thread,
            args=(source, output, files, self.profile_var.get().lower()))
        thread.daemon = True
        thread.start()

    def _optimize_thread(self, source, output, rows, profile):
        total = len(rows)
        results = []
        for index, row in enumerate(rows):
            destination = output_path_for(source, output, row["source"])
            self.events.put(("started", "optimize", index + 1, total, {
                "source": row["source"], "relative": row["relative"],
                "role": row.get("role", "UNKNOWN"),
                "dimensions": row.get("dimensions", "?"),
                "format": row.get("format", "?"),
                "status": "PROCESSING", "warnings": [], "error": None
            }))
            try:
                if row.get("status") == "ERROR":
                    result = {"status": "error", "error": row.get("error") or "Analysis failed"}
                else:
                    parent_dir = os.path.dirname(destination)
                    if not os.path.isdir(parent_dir):
                        os.makedirs(parent_dir)
                    result = dispatch(
                        "optimize", row["source"], destination,
                        includes_dir=self.includes_dir,
                        options={"profile": profile}, timeout_seconds=300)
                row["result"] = result
                row["status"] = result.get("status", "ERROR")
                row["error"] = result.get("error") or result.get("message")
                row["details"] = result.get("details") or row.get("details") or {}
                row["destination"] = result.get("result_path") or destination
            except Exception as error:
                row["status"] = "ERROR"
                row["error"] = str(error)
                row["result"] = {"status": "error", "error": str(error)}
            results.append(row)
            self.events.put(("progress", "optimize", index + 1, total, row))
        summary = {
            "source_folder": source,
            "output_folder": output,
            "profile": profile,
            "created": time.strftime("%Y-%m-%d %H:%M:%S"),
            "total": total,
            "success": sum(1 for row in results if str(row.get("status")).upper() == "SUCCESS"),
            "skipped": sum(1 for row in results if str(row.get("status")).upper() == "SKIPPED"),
            "errors": sum(1 for row in results if str(row.get("status")).upper() not in ("SUCCESS", "SKIPPED")),
            "files": results
        }
        try:
            stamp = time.strftime("%Y%m%d_%H%M%S")
            json_path = os.path.join(output, "dds_optimization_report_%s.json" % stamp)
            csv_path = os.path.join(output, "dds_optimization_report_%s.csv" % stamp)
            suffix = 1
            while os.path.exists(json_path) or os.path.exists(csv_path):
                json_path = os.path.join(output, "dds_optimization_report_%s_%d.json" % (stamp, suffix))
                csv_path = os.path.join(output, "dds_optimization_report_%s_%d.csv" % (stamp, suffix))
                suffix += 1
            with open(json_path, "wb") as handle:
                handle.write(json.dumps(summary, indent=2, ensure_ascii=True).encode("utf-8"))
            self._write_csv(csv_path, results)
            summary["json_report"] = json_path
            summary["csv_report"] = csv_path
        except Exception as error:
            summary["report_error"] = str(error)
        self.events.put(("done", "optimize", results, summary))

    def _write_csv(self, path, rows):
        import csv
        if sys.version_info[0] >= 3:
            import io
            handle = io.open(path, "w", encoding="utf-8", newline="")
        else:
            handle = open(path, "wb")
        try:
            writer = csv.writer(handle)
            writer.writerow(["source", "role", "status", "source_format",
                             "output_format", "source_bytes", "output_bytes",
                             "gpu_bytes_before", "gpu_bytes_after", "error"])
            for row in rows:
                details = row.get("details") or {}
                plan = row.get("plan") or details.get("plan") or {}
                writer.writerow([
                    _safe_text(row.get("relative")),
                    _safe_text(row.get("role")),
                    _safe_text(row.get("status")),
                    _safe_text(plan.get("source_format") or row.get("format")),
                    _safe_text(details.get("output_format")),
                    details.get("source_file_size", ""),
                    details.get("output_file_size", ""),
                    (plan.get("estimated_gpu_bytes", "")),
                    details.get("output_estimated_gpu_bytes", ""),
                    _safe_text(row.get("error"))
                ])
        finally:
            handle.close()

    def _update_row(self, row):
        result = row.get("result") or {}
        details = row.get("details") or {}
        plan = row.get("plan") or details.get("plan") or {}
        result_format = details.get("output_format")
        if not result_format:
            source_format = plan.get("source_format") or row.get("format", "?")
            target_format = plan.get("target_format")
            result_format = "%s -> %s" % (
                source_format, target_format or "Preserve")
        notes = row.get("error") or "; ".join(row.get("warnings") or [])
        if details.get("output_dimensions"):
            dimensions = " x ".join(str(v) for v in details["output_dimensions"])
        else:
            dimensions = row.get("dimensions", "?")
        values = (row.get("role", "?"), dimensions, result_format,
                  str(row.get("status", "?")).upper(), notes)
        iid = row.get("relative")
        if self.tree.exists(iid):
            self.tree.item(iid, values=values)
        else:
            self.tree.insert("", tk.END, iid=iid, text=iid, values=values)

    def _poll_events(self):
        if self._closing:
            return
        try:
            while True:
                event = self.events.get_nowait()
                kind = event[0]
                if kind == "started":
                    mode, current, total, row = event[1:]
                    self._update_row(row)
                    self.status_var.set(
                        "%s %d / %d: %s" % (mode.title(), current, total, row.get("relative")))
                elif kind == "progress":
                    mode, current, total, row = event[1:]
                    self.progress_var.set((float(current) / max(1, total)) * 100.0)
                    self._update_row(row)
                    self.status_var.set(
                        "%s: %d / %d — %s" % (mode.title(), current, total, row.get("relative")))
                elif kind == "done":
                    mode = event[1]
                    if mode == "analyze":
                        self.rows = event[2]
                        self.preview_profile = self.profile_var.get().lower()
                        self._set_busy(False, "Analysis complete: %d textures. Review the list, then Optimize." % len(self.rows))
                    else:
                        results, summary = event[2], event[3]
                        self.rows = results
                        self.preview_profile = None
                        self._set_busy(False, "Finished: %(success)d optimized, %(skipped)d skipped, %(errors)d errors." % summary)
                        self._show_summary(summary)
        except queue.Empty:
            pass
        try:
            if self.winfo_exists():
                self.after(100, self._poll_events)
        except Exception:
            pass

    def _show_summary(self, summary):
        text = ("Optimized: %(success)d\nSkipped: %(skipped)d\nErrors: %(errors)d" % summary)
        if summary.get("json_report"):
            text += "\n\nJSON report:\n" + summary["json_report"]
        if summary.get("csv_report"):
            text += "\n\nCSV report:\n" + summary["csv_report"]
        if summary.get("report_error"):
            text += "\n\nReport error: " + summary["report_error"]
        messagebox.showinfo("DDS Optimization Complete", text, parent=self)

    def _on_close(self):
        if self.busy:
            messagebox.showwarning(
                "DDS Processing",
                "Wait for the current background operation to finish before closing this window.",
                parent=self)
            return
        self._closing = True
        self.destroy()
