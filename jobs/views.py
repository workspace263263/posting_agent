from agents.exceptions import JobGenerationError
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from jobs.serializers import JobCreateSerializer, JobDetailSerializer, JobPostingSerializer
from services.job_service import JobService


class JobListCreateView(APIView):
    def get(self, request):
        jobs = JobService.list_jobs()
        serializer = JobDetailSerializer(jobs, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = JobCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        job = JobService.create_job(**serializer.validated_data)
        return Response(JobDetailSerializer(job).data, status=status.HTTP_201_CREATED)


class JobGenerateView(APIView):
    def post(self, request, job_id: int):
        try:
            job = JobService.generate_job(job_id)
        except JobGenerationError as exc:
            return Response(
                {
                    "detail": str(exc),
                    "job_id": job_id,
                },
                status=status.HTTP_502_BAD_GATEWAY,
            )
        return Response(JobDetailSerializer(job).data, status=status.HTTP_200_OK)


class JobPostingView(APIView):
    def post(self, request, job_id: int):
        serializer = JobPostingSerializer(data=request.data or {})
        serializer.is_valid(raise_exception=True)
        result = JobService.post_job(job_id=job_id, platforms=serializer.validated_data["platforms"])
        return Response(result, status=status.HTTP_200_OK)
