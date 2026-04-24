class AppError(Exception): pass
class ConfigError(AppError): pass
class ModelError(AppError): pass
class CameraError(AppError): pass
class DeviceError(AppError): pass
class NetworkError(AppError): pass
