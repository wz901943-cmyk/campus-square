import 'package:campus_square/main.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  testWidgets('engineering shell renders without services', (tester) async {
    await tester.pumpWidget(const EngineeringShell());
    expect(find.text('工程骨架'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });
}
