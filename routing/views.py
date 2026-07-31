import json
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RouteRequestSerializer
from .services.route_planner import plan_route
from django.shortcuts import render
class RoutePlanView(APIView):
    def post(self,request):
        serializer=RouteRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            result=plan_route(serializer.validated_data["start"],serializer.validated_data["finish"],)
        except ValueError as e:
            return Response({"error":str(e)},status=422)
        return Response(result)
    
def route_map_view(request):
    start=request.GET.get("start","")
    finish=request.GET.get("finish","")
    context={"start":start,"finish":finish,"plan_json":"null","error":None}
    if start and finish:
        try:
            result=plan_route(start,finish)
            context["plan_json"]=json.dumps(result)
        except ValueError as e:
            context["error"]=str(e)
    return render(request, "routing/map.html", context)