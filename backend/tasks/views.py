from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .scoring import calculate_priority


class AnalyzeTasksView(APIView):
    """POST /api/tasks/analyze/"""

    def post(self, request):
        data = request.data

        # Accept raw array OR {"tasks":[...]}
        if isinstance(data, list):
            tasks = data
        elif isinstance(data, dict) and "tasks" in data:
            tasks = data["tasks"]
        else:
            return Response(
                {"error": "Send a JSON array of tasks."},
                status=status.HTTP_400_BAD_REQUEST
            )

        scored = []
        for t in tasks:
            score, explanation = calculate_priority(t)
            t["score"] = score
            t["explanation"] = explanation
            scored.append(t)

        scored.sort(key=lambda x: x["score"], reverse=True)
        return Response(scored, status=200)


class SuggestTasksView(APIView):
    """GET /api/tasks/suggest/?tasks=[...]"""

    def get(self, request):
        tasks_json = request.query_params.get("tasks")

        if not tasks_json:
            return Response({"error": "No tasks provided"}, status=400)

        import json
        try:
            tasks = json.loads(tasks_json)
        except:
            return Response({"error": "Invalid JSON"}, status=400)

        scored = []
        for t in tasks:
            score, explanation = calculate_priority(t)
            t["score"] = score
            t["explanation"] = explanation
            scored.append(t)

        scored.sort(key=lambda x: x["score"], reverse=True)
        return Response(scored[:3], status=200)
