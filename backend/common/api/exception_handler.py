from typing import Any

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler as drf_exception_handler

from common.errors import DomainError

_DRF_CODES = {
    status.HTTP_400_BAD_REQUEST: 'invalid',
    status.HTTP_403_FORBIDDEN: 'forbidden',
    status.HTTP_404_NOT_FOUND: 'not_found',
    status.HTTP_405_METHOD_NOT_ALLOWED: 'method_not_allowed',
}


def _status_for_code(code: str) -> int:
    if code.endswith('_not_found'):
        return status.HTTP_404_NOT_FOUND
    if code.endswith('_conflict'):
        return status.HTTP_409_CONFLICT
    if code.endswith('_forbidden'):
        return status.HTTP_403_FORBIDDEN
    return status.HTTP_400_BAD_REQUEST


def _domain_error_response(exc: DomainError) -> Response:
    payload: dict[str, Any] = {'detail': exc.message, 'code': exc.code}
    if exc.fields:
        payload['fields'] = exc.fields
    return Response(payload, status=_status_for_code(exc.code))


def _join_messages(messages: Any) -> str:
    if isinstance(messages, list):
        return ' '.join(str(message) for message in messages)
    return str(messages)


def _fields_from_data(data: Any) -> dict[str, str]:
    if not isinstance(data, dict):
        return {'non_field_errors': _join_messages(data)}
    return {field: _join_messages(messages) for field, messages in data.items()}


def _drf_error_response(response: Response) -> Response:
    data = response.data
    code = _DRF_CODES.get(response.status_code, 'http_error')
    if isinstance(data, dict) and set(data) == {'detail'}:
        payload: dict[str, Any] = {'detail': str(data['detail']), 'code': code}
        return Response(payload, status=response.status_code)
    payload = {
        'detail': 'Ошибка валидации данных',
        'code': code,
        'fields': _fields_from_data(data),
    }
    return Response(payload, status=response.status_code)


def exception_handler(exc: Exception, context: dict[str, Any]) -> Response | None:
    """Единственное место, где доменный код превращается в HTTP-статус."""
    if isinstance(exc, DomainError):
        return _domain_error_response(exc)
    response = drf_exception_handler(exc, context)
    if response is None:
        return None
    return _drf_error_response(response)
