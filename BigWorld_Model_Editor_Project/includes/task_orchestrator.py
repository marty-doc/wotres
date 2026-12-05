# -*- coding: utf-8 -*-
"""
Центральный диспетчер фоновых заданий редактора.
Совместимость: Python 2.7 / Python 3.

Оркестратор не пишет в лог и не обращается к GUI. Все события передаются
через отдельную очередь, которую периодически опрашивает главный поток Tk.
"""
import threading
try:
    import Queue
except ImportError:
    import queue as Queue
import time
import traceback


class TaskOrchestrator(object):
    """Управляет очередью, потоками заданий и аварийными событиями."""

    def __init__(self, max_workers=4):
        self.max_workers = max(1, int(max_workers))
        self._tasks = Queue.Queue()
        self._events = Queue.Queue()
        # Critical failures are isolated from ordinary progress notifications.
        self._critical_events = Queue.Queue()
        self._stop_event = threading.Event()
        self._lock = threading.Lock()
        self._active = {}
        self._next_id = 1
        self._fatal_reported = False
        self._stopping = False
        self._manager = threading.Thread(
            target=self._manager_guard,
            name="TaskOrchestrator",
        )
        self._manager.daemon = True
        self._manager.start()

    def submit(self, task):
        """Поставить задание в очередь и вернуть его уникальный ID."""
        if not isinstance(task, dict):
            raise TypeError("Task must be a dictionary")
        if self._stopping or self._stop_event.is_set():
            raise RuntimeError("Task orchestrator is shutting down")
        with self._lock:
            task_id = "TASK-%06d" % self._next_id
            self._next_id += 1
        item = dict(task)
        item["task_id"] = task_id
        item.setdefault("submitted_at", time.time())
        self._tasks.put(item)
        self._events.put({
            "event": "TASK_QUEUED",
            "task_id": task_id,
            "operation": item.get("operation", "UNKNOWN")
        })
        return task_id

    def get_events(self, limit=100):
        """Return critical events first, then ordinary notifications."""
        result = []
        count = max(1, int(limit))
        for unused in range(count):
            try:
                result.append(self._critical_events.get_nowait())
            except Queue.Empty:
                break
        for unused in range(max(0, count - len(result))):
            try:
                result.append(self._events.get_nowait())
            except Queue.Empty:
                break
        return result

    def is_alive(self):
        return self._manager.is_alive()

    def is_idle(self):
        """True only after queued work and all worker threads have finished."""
        if not self._tasks.empty():
            return False
        for thread in list(self._active.values()):
            if thread.is_alive():
                return False
        return self._events.empty() and self._critical_events.empty()

    def _manager_guard(self):
        try:
            self._manager_loop()
        except BaseException:
            self._emit_fatal("Unhandled exception in orchestrator manager")
            self._cancel_queued_after_fatal()

    def _cancel_queued_after_fatal(self):
        """Return queued tasks as cancelled if the manager itself has failed."""
        while True:
            try:
                task = self._tasks.get_nowait()
            except Queue.Empty:
                break
            self._events.put({
                "event": "TASK_RESULT",
                "task_id": task.get("task_id"),
                "operation": task.get("operation"),
                "result": {
                    "status": "CANCELLED",
                    "operation": task.get("operation"),
                    "source_file": task.get("source_path"),
                    "error_code": "ORCHESTRATOR_FAILED",
                    "message": "Task was not started because the orchestrator failed",
                    "warnings": []
                }
            })

    def _manager_loop(self):
        while not self._stop_event.is_set():
            self._reap_finished()
            if len(self._active) >= self.max_workers:
                self._stop_event.wait(0.05)
                continue
            try:
                task = self._tasks.get(True, 0.10)
            except Queue.Empty:
                continue
            if self._stop_event.is_set():
                break
            self._start_task(task)

        # Не запускаем новые задания при остановке. Ожидающие задания
        # остаются незапущенными и будут отмечены как отменённые.
        while True:
            try:
                task = self._tasks.get_nowait()
            except Queue.Empty:
                break
            self._events.put({
                "event": "TASK_RESULT",
                "task_id": task.get("task_id"),
                "operation": task.get("operation"),
                "result": {
                    "status": "CANCELLED",
                    "operation": task.get("operation"),
                    "source_file": task.get("source_path"),
                    "message": "Orchestrator is shutting down"
                }
            })
        while self._active:
            self._reap_finished()
            self._stop_event.wait(0.05)

    def _start_task(self, task):
        task_id = task.get("task_id")
        thread = threading.Thread(
            target=self._run_task_guard,
            args=(task,),
            name="Worker-" + str(task_id)
        )
        thread.daemon = True
        self._active[task_id] = thread
        self._events.put({
            "event": "TASK_STARTED",
            "task_id": task_id,
            "operation": task.get("operation", "UNKNOWN")
        })
        try:
            thread.start()
        except BaseException as error:
            self._active.pop(task_id, None)
            self._events.put({
                "event": "TASK_RESULT",
                "task_id": task_id,
                "operation": task.get("operation", "UNKNOWN"),
                "result": {
                    "status": "ERROR",
                    "operation": task.get("operation", "UNKNOWN"),
                    "source_file": task.get("source_path"),
                    "output_file": task.get("destination_path"),
                    "error_code": "WORKER_THREAD_START_FAILED",
                    "error_type": error.__class__.__name__,
                    "message": str(error),
                    "traceback": traceback.format_exc(),
                    "details": traceback.format_exc(),
                    "warnings": []
                }
            })

    def _run_task_guard(self, task):
        task_id = task.get("task_id")
        try:
            from includes.worker_dispatcher import dispatch
            result = dispatch(
                task.get("operation", "check"),
                task.get("source_path"),
                task.get("destination_path")
            )
            if not isinstance(result, dict):
                raise TypeError("Worker returned a non-dictionary result")
        except BaseException as error:
            result = {
                "status": "ERROR",
                "operation": task.get("operation", "UNKNOWN"),
                "source_file": task.get("source_path"),
                "output_file": task.get("destination_path"),
                "error_code": "WORKER_DISPATCH_FAILED",
                "error_type": error.__class__.__name__,
                "message": str(error),
                "details": traceback.format_exc(),
                "traceback": traceback.format_exc(),
                "warnings": []
            }
        result["task_id"] = task_id
        self._events.put({
            "event": "TASK_RESULT",
            "task_id": task_id,
            "operation": task.get("operation", "UNKNOWN"),
            "result": result
        })

    def _reap_finished(self):
        finished = []
        for task_id, thread in list(self._active.items()):
            if not thread.is_alive():
                finished.append(task_id)
        for task_id in finished:
            self._active.pop(task_id, None)

    def _emit_fatal(self, message):
        if self._fatal_reported:
            return
        self._fatal_reported = True
        self._critical_events.put({
            "event": "ORCHESTRATOR_FATAL",
            "component": "TASK_ORCHESTRATOR",
            "error_type": "OrchestratorError",
            "message": message,
            "traceback": traceback.format_exc(),
            "timestamp": time.time()
        })

    def shutdown(self, wait=False, timeout=2.0):
        """Запросить остановку; не блокировать GUI длительным ожиданием."""
        self._stopping = True
        self._stop_event.set()
        if wait and self._manager.is_alive():
            self._manager.join(max(0.0, float(timeout)))
