// Flutter UI Main Entry Point
import 'package:flutter/material.dart';

void main() => runApp(FocusGuardApp());

class FocusGuardApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'FocusGuard',
      home: HomeDashboard(),
    );
  }
}

class HomeDashboard extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('Focus Dashboard')),
      body: Center(child: Text('Welcome to FocusGuard')),
    );
  }
}
