Coloca aquí el archivo exportado por el pipeline ML:

  ml/artifacts/crop_model.onnx  →  copiar a  assets/models/crop_model.onnx

Luego en pubspec.yaml añade:

  flutter:
    assets:
      - assets/models/crop_model.onnx

Y agrega la dependencia `onnxruntime` para inferencia on-device (solo Android/iOS de referencia; ver documentación del paquete).
