import 'package:flutter/material.dart';

void main() => runApp(RuralEduApp());

class RuralEduApp extends StatelessWidget {
    @override
    Widget build(BuildContext context) {
        return MaterialApp(
            title: 'Rural Gamified Learning',
            theme: ThemeData(primarySwatch: Colors.green),
            home: HomeScreen(),
        );
    }
}

class HomeScreen extends StatelessWidget {
    final List<Lesson> lessons = [
        Lesson('Math Basics', 'Learn numbers and simple math.', 10),
        Lesson('Science Fun', 'Discover nature and experiments.', 15),
        Lesson('Language Skills', 'Improve reading and writing.', 12),
    ];

    @override
    Widget build(BuildContext context) {
        return Scaffold(
            appBar: AppBar(title: Text('Rural Gamified Learning')),
            body: ListView.builder(
                itemCount: lessons.length,
                itemBuilder: (context, index) {
                    final lesson = lessons[index];
                    return Card(
                        child: ListTile(
                            title: Text(lesson.title),
                            subtitle: Text(lesson.description),
                            trailing: Icon(Icons.arrow_forward),
                            onTap: () {
                                Navigator.push(
                                    context,
                                    MaterialPageRoute(
                                        builder: (_) => LessonScreen(lesson: lesson),
                                    ),
                                );
                            },
                        ),
                    );
                },
            ),
        );
    }
}

class Lesson {
    final String title;
    final String description;
    final int points;

    Lesson(this.title, this.description, this.points);
}

class LessonScreen extends StatefulWidget {
    final Lesson lesson;

    LessonScreen({required this.lesson});

    @override
    _LessonScreenState createState() => _LessonScreenState();
}

class _LessonScreenState extends State<LessonScreen> {
    int score = 0;
    int questionIndex = 0;

    final List<Question> questions = [
        Question('What is 2 + 2?', ['3', '4', '5'], 1),
        Question('Which is a plant?', ['Dog', 'Tree', 'Car'], 1),
        Question('Select the vowel:', ['B', 'E', 'G'], 1),
    ];

    void answerQuestion(int selected) {
        if (questions[questionIndex].correctIndex == selected) {
            setState(() {
                score += widget.lesson.points;
            });
        }
        setState(() {
            questionIndex++;
        });
    }

    @override
    Widget build(BuildContext context) {
        if (questionIndex >= questions.length) {
            return Scaffold(
                appBar: AppBar(title: Text(widget.lesson.title)),
                body: Center(
                    child: Column(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: [
                            Text('Lesson Complete!', style: TextStyle(fontSize: 24)),
                            Text('Score: $score', style: TextStyle(fontSize: 20)),
                            ElevatedButton(
                                child: Text('Back to Lessons'),
                                onPressed: () => Navigator.pop(context),
                            ),
                        ],
                    ),
                ),
            );
        }

        final question = questions[questionIndex];
        return Scaffold(
            appBar: AppBar(title: Text(widget.lesson.title)),
            body: Padding(
                padding: const EdgeInsets.all(16.0),
                child: Column(
                    children: [
                        Text(question.text, style: TextStyle(fontSize: 20)),
                        ...List.generate(question.options.length, (i) {
                            return ListTile(
                                title: Text(question.options[i]),
                                leading: Radio(
                                    value: i,
                                    groupValue: null,
                                    onChanged: (_) => answerQuestion(i),
                                ),
                            );
                        }),
                        SizedBox(height: 20),
                        Text('Score: $score'),
                    ],
                ),
            ),
        );
    }
}

class Question {
    final String text;
    final List<String> options;
    final int correctIndex;

    Question(this.text, this.options, this.correctIndex);
}