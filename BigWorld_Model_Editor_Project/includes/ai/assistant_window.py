# -*- coding: utf-8 -*-
"""Standalone Tkinter chat window for the BigWorld AI assistant."""
from __future__ import print_function
try:
    import Tkinter as tk
    import ttk
except ImportError:
    import tkinter as tk
    from tkinter import ttk


class AIAssistantWindow(tk.Toplevel):
    def __init__(self, master, manager):
        tk.Toplevel.__init__(self, master)
        self.manager = manager
        self.title("BigWorld AI Assistant — Model Research")
        self.geometry("900x680")
        self.minsize(680, 480)
        self._poll_id = None
        self._closed = False
        self.provider_var = tk.StringVar()
        self.provider_var.set("Local")
        self.status_var = tk.StringVar()
        self.status_var.set("Ready — read-only project access")
        self._build_ui()
        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self._poll_id = self.after(150, self._poll)

    def _as_unicode(self, value):
        """Normalize Tk/provider text to Unicode for reliable Cyrillic display."""
        try:
            unicode_type = unicode
        except NameError:
            unicode_type = str
        if isinstance(value, unicode_type):
            return value
        if value is None:
            return u""
        if not isinstance(value, bytes):
            try:
                return unicode_type(value)
            except Exception:
                return u""
        for encoding in ("utf-8", "cp1251"):
            try:
                return value.decode(encoding)
            except Exception:
                pass
        try:
            return value.decode("latin-1")
        except Exception:
            return u""

    def _build_ui(self):
        top = ttk.Frame(self)
        top.pack(fill=tk.X, padx=8, pady=8)
        ttk.Label(top, text="Answer with:").pack(side=tk.LEFT)
        self.provider_combo = ttk.Combobox(
            top, textvariable=self.provider_var, state="readonly",
            values=("Local", "Internet"), width=14
        )
        self.provider_combo.pack(side=tk.LEFT, padx=6)
        ttk.Label(top, text="Project-wide read-only research").pack(side=tk.LEFT, padx=10)
        ttk.Label(self, textvariable=self.status_var, anchor=tk.W).pack(
            fill=tk.X, padx=10, pady=(0, 6))
        body = ttk.Frame(self)
        body.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))
        # Use a Windows font with Cyrillic glyphs and keep all chat text Unicode.
        chat_font = ("Segoe UI", 10)
        self.output = tk.Text(body, wrap=tk.WORD, state=tk.DISABLED, font=chat_font)
        scroll = ttk.Scrollbar(body, orient=tk.VERTICAL, command=self.output.yview)
        self.output.configure(yscrollcommand=scroll.set)
        self.output.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        bottom = ttk.Frame(self)
        bottom.pack(fill=tk.X, padx=8, pady=(0, 8))
        self.question_var = tk.StringVar()
        self.question_entry = ttk.Entry(bottom, textvariable=self.question_var,
                                        font=("Segoe UI", 10))
        self.question_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 6))
        self.question_entry.bind("<Return>", self._send_event)
        self.send_button = ttk.Button(bottom, text="Send", command=self._send)
        self.send_button.pack(side=tk.RIGHT)
        self._write("BigWorld AI is ready. Ask about model/resource formats, a selected resource, or the project knowledge base.\n")
        self._write("The assistant retrieves relevant readable project files for each question. Binary resources are not uploaded automatically.\n\n")
        self._update_provider_options()

    def _update_provider_options(self):
        if self.manager.mode == "Local":
            self.provider_combo.configure(values=("Local",))
            self.provider_var.set("Local")
        else:
            self.provider_combo.configure(values=("Local", "Internet"))
        if not self.manager.is_running() or self.manager.is_busy():
            self.send_button.configure(state=tk.DISABLED)
        else:
            self.send_button.configure(state=tk.NORMAL)

    def on_mode_changed(self):
        self._update_provider_options()

    def on_ai_stopped(self):
        self.status_var.set("AI stopped — main editor remains available")
        self.send_button.configure(state=tk.DISABLED)

    def on_ai_started(self):
        self.status_var.set("Ready — project-wide read-only research")
        self._update_provider_options()

    def _write(self, value):
        value = self._as_unicode(value)
        self.output.configure(state=tk.NORMAL)
        self.output.insert(tk.END, value)
        self.output.see(tk.END)
        self.output.configure(state=tk.DISABLED)

    def _send_event(self, event):
        self._send()
        return "break"

    def _send(self):
        question = self._as_unicode(self.question_var.get()).strip()
        if not question:
            return
        provider = self.provider_var.get()
        try:
            self.manager.submit(question, provider)
        except Exception as error:
            self.status_var.set(str(error))
            return
        self._write("YOU [%s]: %s\n\n" % (provider, question))
        self.question_var.set("")
        self.status_var.set("Researching project files and waiting for %s..." % provider)
        self.send_button.configure(state=tk.DISABLED)

    def _poll(self):
        if self._closed:
            return
        try:
            for event in self.manager.poll_events():
                if event.get("type") == "answer":
                    self._write("AI [%s]:\n%s\n\n" % (
                        event.get("provider", "AI"), event.get("answer", "")))
                    self.status_var.set("Answer ready")
                elif event.get("type") == "error":
                    self._write("AI ERROR [%s]: %s\n\n" % (
                        event.get("provider", "AI"), event.get("message", "Unknown error")))
                    self.status_var.set("Request failed")
            self._update_provider_options()
        except Exception:
            self.status_var.set("Could not update assistant window")
        self._poll_id = self.after(150, self._poll)

    def _on_close(self):
        self._closed = True
        if self._poll_id is not None:
            try:
                self.after_cancel(self._poll_id)
            except Exception:
                pass
        self.destroy()
