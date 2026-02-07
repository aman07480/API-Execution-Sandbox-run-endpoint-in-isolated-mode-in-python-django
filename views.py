from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import SandboxSerializer
from .sandbox_executor import run_code_in_sandbox
from .permissions import IsAdminSandbox


class SandboxExecutionView(APIView):
    permission_classes = [IsAdminSandbox]

    def post(self, request):
        serializer = SandboxSerializer(data=request.data)

        if serializer.is_valid():
            code = serializer.validated_data["code"]
            result = run_code_in_sandbox(code)

            return Response({
                "status": "executed",
                "result": result
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
