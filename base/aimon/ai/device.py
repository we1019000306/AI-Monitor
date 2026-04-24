import platform, multiprocessing
from aimon.common.logger import Logger

class DeviceSelector:
    @staticmethod
    def detect() -> str:
        log = Logger()
        try:
            import torch
            if torch.cuda.is_available():
                log.info(f"设备: CUDA ({torch.cuda.get_device_name(0)})")
                return "cuda"
        except: pass
        try:
            import torch
            if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
                log.info("设备: Apple MPS")
                return "mps"
        except: pass
        try:
            import onnxruntime
            providers = onnxruntime.get_available_providers()
            log.info(f"设备: ONNX ({providers})")
            return "onnx"
        except: pass
        log.info(f"设备: CPU ({multiprocessing.cpu_count()}核)")
        return "cpu"

    @staticmethod
    def info() -> dict:
        return {
            "platform": platform.platform(),
            "device": DeviceSelector.detect(),
            "cpu_cores": multiprocessing.cpu_count(),
        }
