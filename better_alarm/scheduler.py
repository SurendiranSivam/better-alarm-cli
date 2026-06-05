import time
import threading
import logging
from datetime import datetime
from .service import AlarmService
from .storage import JsonStorage

logger = logging.getLogger(__name__)

class Scheduler:
    def __init__(self, service: AlarmService, poll_interval: int = 5):
        self.service = service
        self.poll_interval = poll_interval
        self._running = False
        self._thread = None

    def start(self):
        if self._running:
            return
        self._running = True
        self._thread = threading.Thread(target=self._run_loop, daemon=True)
        self._thread.start()
        logger.info("Scheduler started.")

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join()
        logger.info("Scheduler stopped.")

    def _run_loop(self):
        while self._running:
            try:
                self._check_alarms()
            except Exception as e:
                logger.error(f"Scheduler error: {e}", exc_info=True)
            time.sleep(self.poll_interval)

    def _check_alarms(self):
        alarms = self.service.storage.load_alarms()
        now = datetime.now()
        updated = False

        for alarm in alarms:
            if alarm.enabled and not alarm.triggered and alarm.time <= now:
                self._trigger_alarm(alarm)
                alarm.triggered = True
                alarm.enabled = False
                updated = True

        if updated:
            self.service.storage.save_alarms(alarms)

    def _trigger_alarm(self, alarm):
        print(f"\n[ALARM TRIGGERED] {alarm.time.strftime('%H:%M')} - {alarm.category} (ID: {alarm.id[:8]})")
        print("\a") # ASCII bell
        logger.info(f"Alarm triggered: {alarm.id}")
