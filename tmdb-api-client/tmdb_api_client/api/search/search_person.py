from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.person_list_page import PersonListPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    query: str,
    include_adult: bool | Unset = False,
    language: str | Unset = "en-US",
    page: int | Unset = 1,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["query"] = query

    params["include_adult"] = include_adult

    params["language"] = language

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/search/person",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PersonListPage | None:
    if response.status_code == 200:
        response_200 = PersonListPage.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PersonListPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str,
    include_adult: bool | Unset = False,
    language: str | Unset = "en-US",
    page: int | Unset = 1,
) -> Response[Error | PersonListPage]:
    """Person

     Search for people by their name and also known as names.

    Args:
        query (str):
        include_adult (bool | Unset):  Default: False.
        language (str | Unset):  Default: 'en-US'.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PersonListPage]
    """

    kwargs = _get_kwargs(
        query=query,
        include_adult=include_adult,
        language=language,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    query: str,
    include_adult: bool | Unset = False,
    language: str | Unset = "en-US",
    page: int | Unset = 1,
) -> Error | PersonListPage | None:
    """Person

     Search for people by their name and also known as names.

    Args:
        query (str):
        include_adult (bool | Unset):  Default: False.
        language (str | Unset):  Default: 'en-US'.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PersonListPage
    """

    return sync_detailed(
        client=client,
        query=query,
        include_adult=include_adult,
        language=language,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str,
    include_adult: bool | Unset = False,
    language: str | Unset = "en-US",
    page: int | Unset = 1,
) -> Response[Error | PersonListPage]:
    """Person

     Search for people by their name and also known as names.

    Args:
        query (str):
        include_adult (bool | Unset):  Default: False.
        language (str | Unset):  Default: 'en-US'.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PersonListPage]
    """

    kwargs = _get_kwargs(
        query=query,
        include_adult=include_adult,
        language=language,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    query: str,
    include_adult: bool | Unset = False,
    language: str | Unset = "en-US",
    page: int | Unset = 1,
) -> Error | PersonListPage | None:
    """Person

     Search for people by their name and also known as names.

    Args:
        query (str):
        include_adult (bool | Unset):  Default: False.
        language (str | Unset):  Default: 'en-US'.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PersonListPage
    """

    return (
        await asyncio_detailed(
            client=client,
            query=query,
            include_adult=include_adult,
            language=language,
            page=page,
        )
    ).parsed
