"""Тонкие базовые вьюхи: разбор входа, вызов слоя сценариев, сериализация."""

from collections.abc import Callable
from typing import ClassVar
from uuid import UUID

from django.db.models import Model, QuerySet
from django.http import HttpRequest, JsonResponse
from rest_framework import serializers, status
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from common.api.pagination import DefaultPagination


def health(_request: HttpRequest) -> JsonResponse:
    return JsonResponse({'status': 'ok'})


class ListCreateView(APIView):
    """GET — постраничный список, POST — создание сущности."""

    list_items: ClassVar[Callable[[], QuerySet[Model]]]
    create_item: ClassVar[Callable[..., Model]]
    read_serializer_class: ClassVar[type[serializers.ModelSerializer]]
    create_serializer_class: ClassVar[type[serializers.Serializer]]

    def get(self, request: Request) -> Response:
        paginator = DefaultPagination()
        page = paginator.paginate_queryset(type(self).list_items(), request, view=self)
        serializer = self.read_serializer_class(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    def post(self, request: Request) -> Response:
        serializer = self.create_serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = type(self).create_item(**serializer.validated_data)
        return Response(
            self.read_serializer_class(item).data,
            status=status.HTTP_201_CREATED,
        )


class RetrieveView(APIView):
    """GET — сущность по идентификатору."""

    read_serializer_class: ClassVar[type[serializers.ModelSerializer]]

    def get(self, request: Request, pk: UUID) -> Response:
        item = self.get_item(pk)
        return Response(self.read_serializer_class(item).data)

    def get_item(self, pk: UUID) -> Model:
        raise NotImplementedError
