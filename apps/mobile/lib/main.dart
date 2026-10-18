import 'package:flutter/widgets.dart';

void main() => runApp(const EngineeringShell());

class EngineeringShell extends StatelessWidget {
  const EngineeringShell({super.key});

  @override
  Widget build(BuildContext context) =>
      WidgetsApp(color: const Color(0xFFFFFFFF), builder: _buildShell);

  static Widget _buildShell(BuildContext context, Widget? child) =>
      const Center(child: Text('工程骨架'));
}
