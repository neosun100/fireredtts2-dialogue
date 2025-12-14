import os
import time
import threading
import torch
import gc

class GPUManager:
    def __init__(self, idle_timeout=60):
        self.model = None
        self.last_used = time.time()
        self.idle_timeout = idle_timeout
        self.lock = threading.Lock()
        self._monitor_thread = None
        self._stop_monitor = False
        
    def get_model(self, load_func):
        with self.lock:
            if self.model is None:
                self.model = load_func()
            self.last_used = time.time()
            self._start_monitor()
            return self.model
    
    def _start_monitor(self):
        if self._monitor_thread is None or not self._monitor_thread.is_alive():
            self._stop_monitor = False
            self._monitor_thread = threading.Thread(target=self._monitor_idle, daemon=True)
            self._monitor_thread.start()
    
    def _monitor_idle(self):
        while not self._stop_monitor:
            time.sleep(10)
            with self.lock:
                if self.model is not None and time.time() - self.last_used > self.idle_timeout:
                    self._offload()
    
    def _offload(self):
        if self.model is not None:
            del self.model
            self.model = None
            gc.collect()
            torch.cuda.empty_cache()
            print(f"[GPU Manager] Model offloaded after {self.idle_timeout}s idle")
    
    def force_offload(self):
        with self.lock:
            self._offload()
    
    def get_status(self):
        with self.lock:
            return {
                'loaded': self.model is not None,
                'idle_time': time.time() - self.last_used if self.model else 0,
                'gpu_memory': torch.cuda.memory_allocated() / 1024**3 if torch.cuda.is_available() else 0
            }

gpu_manager = GPUManager(idle_timeout=int(os.getenv('GPU_IDLE_TIMEOUT', 60)))
