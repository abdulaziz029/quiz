import random
from django.shortcuts import render
from .models import Word


def home(request):

    words = list(Word.objects.all())

    if len(words) < 4:
        return render(request, "home.html", {
            "error": "Kamida 4 ta so'z bo'lishi kerak."
        })

    result = None
    correct_answer = None

    if request.method == "POST":

        word_id = request.POST.get("word_id")
        answer = request.POST.get("answer")

        correct_word = Word.objects.get(id=word_id)

        if answer == correct_word.translation:
            result = True
        else:
            result = False

        correct_answer = correct_word.translation

    # Yangi random savol
    correct_word = random.choice(words)

    other_words = [w for w in words if w.id != correct_word.id]

    wrong_answers = random.sample(other_words, 3)

    options = [correct_word.translation]

    for word in wrong_answers:
        options.append(word.translation)

    random.shuffle(options)

    return render(request, "home.html", {
        "word": correct_word,
        "options": options,
        "result": result,
        "correct_answer": correct_answer,
    })