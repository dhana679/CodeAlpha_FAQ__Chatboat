from rest_framework.decorators import api_view
from rest_framework.response import Response

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .faq_data import faq
from .preprocess import clean


@api_view(["POST"])
def chatbot(request):
    try:
        user = request.data.get("message")

        if not user:
            return Response({
                "answer": "Please enter a question."
            })

        questions = list(faq.keys())

        clean_questions = [clean(q) for q in questions]
        clean_user = clean(user)

        vectorizer = TfidfVectorizer()

        vectors = vectorizer.fit_transform(
            clean_questions + [clean_user]
        )

        similarity = cosine_similarity(
            vectors[-1],
            vectors[:-1]
        )

        index = similarity.argmax()

        return Response({
            "answer": faq[questions[index]]
        })

    except Exception as e:
        print("ERROR:", e)

        return Response({
            "answer": "Sorry, chatbot error occurred.",
            "error": str(e)
        }, status=500)
