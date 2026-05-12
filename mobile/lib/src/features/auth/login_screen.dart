import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:dio/dio.dart';

import '../../core/auth/auth_notifier.dart';
import '../../core/config/api_config.dart';

class LoginScreen extends ConsumerStatefulWidget {
  const LoginScreen({super.key});

  @override
  ConsumerState<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends ConsumerState<LoginScreen> {
  final _formKey = GlobalKey<FormState>();
  final _user = TextEditingController(text: 'agricultor');
  final _pass = TextEditingController(text: 'demo2026');
  late final TextEditingController _apiBaseUrl;
  bool _busy = false;

  @override
  void initState() {
    super.initState();
    _apiBaseUrl = TextEditingController(text: ref.read(apiBaseUrlProvider));
  }

  @override
  void dispose() {
    _user.dispose();
    _pass.dispose();
    _apiBaseUrl.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final auth = ref.watch(authNotifierProvider);
    final apiUrl = ref.watch(apiBaseUrlProvider);
    final running = auth.isLoading || _busy;
    return Scaffold(
      appBar: AppBar(title: const Text('Iniciar sesión')),
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Form(
            key: _formKey,
            child: ListView(
              children: [
                Text(
                  'Agro Pachamarca',
                  style: Theme.of(context).textTheme.headlineSmall,
                  textAlign: TextAlign.center,
                ),
                const SizedBox(height: 8),
                Text(
                  'Usuario de prueba: agricultor / demo2026',
                  style: Theme.of(context).textTheme.bodySmall,
                  textAlign: TextAlign.center,
                ),
                const SizedBox(height: 8),
                Text(
                  'API actual: $apiUrl',
                  style: Theme.of(context).textTheme.bodySmall,
                  textAlign: TextAlign.center,
                ),
                const SizedBox(height: 24),
                TextFormField(
                  controller: _apiBaseUrl,
                  decoration: const InputDecoration(
                    labelText: 'URL API',
                    hintText: 'http://127.0.0.1:8000',
                  ),
                  keyboardType: TextInputType.url,
                  validator: (v) {
                    final value = (v ?? '').trim();
                    if (value.isEmpty) return 'Ingresa la URL del API';
                    final uri = Uri.tryParse(value);
                    if (uri == null || !uri.hasScheme || uri.host.isEmpty) {
                      return 'URL inválida';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 8),
                Align(
                  alignment: Alignment.centerRight,
                  child: TextButton(
                    onPressed: running
                        ? null
                        : () {
                            _apiBaseUrl.text = 'http://127.0.0.1:8000';
                            ref.read(apiBaseUrlProvider.notifier).state = _apiBaseUrl.text;
                            setState(() {});
                          },
                    child: const Text('Usar modo USB (127.0.0.1)'),
                  ),
                ),
                const SizedBox(height: 12),
                TextFormField(
                  controller: _user,
                  decoration: const InputDecoration(labelText: 'Usuario'),
                  textInputAction: TextInputAction.next,
                  validator: (v) =>
                      v == null || v.trim().isEmpty ? 'Ingresa el usuario' : null,
                ),
                const SizedBox(height: 12),
                TextFormField(
                  controller: _pass,
                  decoration: const InputDecoration(labelText: 'Contraseña'),
                  obscureText: true,
                  onFieldSubmitted: (_) => _submit(),
                  validator: (v) =>
                      v == null || v.isEmpty ? 'Ingresa la contraseña' : null,
                ),
                const SizedBox(height: 24),
                if (auth.hasError)
                  Padding(
                    padding: const EdgeInsets.only(bottom: 12),
                    child: Text(
                      _friendlyError(auth.error),
                      style: TextStyle(color: Theme.of(context).colorScheme.error),
                    ),
                  ),
                FilledButton(
                  onPressed: running ? null : _submit,
                  child: running
                      ? const SizedBox(
                          height: 22,
                          width: 22,
                          child: CircularProgressIndicator(strokeWidth: 2),
                        )
                      : const Text('Entrar'),
                ),
                const SizedBox(height: 12),
                OutlinedButton(
                  onPressed: running ? null : _register,
                  child: const Text('Crear cuenta'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Future<void> _submit() async {
    if (!_formKey.currentState!.validate()) return;
    FocusScope.of(context).unfocus();
    ref.read(apiBaseUrlProvider.notifier).state = _apiBaseUrl.text.trim();
    await ref.read(authNotifierProvider.notifier).login(
          _user.text.trim(),
          _pass.text,
        );
  }

  Future<void> _register() async {
    if (!_formKey.currentState!.validate()) return;
    FocusScope.of(context).unfocus();
    ref.read(apiBaseUrlProvider.notifier).state = _apiBaseUrl.text.trim();
    setState(() => _busy = true);
    try {
      await ref.read(authNotifierProvider.notifier).register(
            _user.text.trim(),
            _pass.text,
          );
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Cuenta creada. Ahora puedes iniciar sesión.')),
      );
    } catch (e) {
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text(_friendlyError(e))),
      );
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  String _friendlyError(Object? error) {
    if (error is DioException) {
      if (error.type == DioExceptionType.connectionTimeout ||
          error.type == DioExceptionType.connectionError) {
        return 'No se pudo conectar al servidor. En celular físico usa la IP de tu PC, por ejemplo http://192.168.x.x:8000';
      }
      final detail = error.response?.data;
      if (detail is Map && detail['detail'] is String) {
        return detail['detail'] as String;
      }
      return 'Error de red con el servidor';
    }
    return 'Error al autenticarse';
  }
}
