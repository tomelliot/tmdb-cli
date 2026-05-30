from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.movie_list_page import MovieListPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    query: str,
    include_adult: bool | Unset = False,
    language: str | Unset = "en-US",
    primary_release_year: int | Unset = UNSET,
    page: int | Unset = 1,
    region: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["query"] = query

    params["include_adult"] = include_adult

    params["language"] = language

    params["primary_release_year"] = primary_release_year

    params["page"] = page

    params["region"] = region

    params["year"] = year

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/search/movie",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | MovieListPage | None:
    if response.status_code == 200:
        response_200 = MovieListPage.from_dict(response.json())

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
) -> Response[Error | MovieListPage]:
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
    primary_release_year: int | Unset = UNSET,
    page: int | Unset = 1,
    region: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Response[Error | MovieListPage]:
    """Movie

     Search for movies by their original, translated and alternative titles.

    Args:
        query (str):
        include_adult (bool | Unset):  Default: False.
        language (str | Unset):  Default: 'en-US'.
        primary_release_year (int | Unset):
        page (int | Unset):  Default: 1.
        region (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MovieListPage]
    """

    kwargs = _get_kwargs(
        query=query,
        include_adult=include_adult,
        language=language,
        primary_release_year=primary_release_year,
        page=page,
        region=region,
        year=year,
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
    primary_release_year: int | Unset = UNSET,
    page: int | Unset = 1,
    region: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Error | MovieListPage | None:
    """Movie

     Search for movies by their original, translated and alternative titles.

    Args:
        query (str):
        include_adult (bool | Unset):  Default: False.
        language (str | Unset):  Default: 'en-US'.
        primary_release_year (int | Unset):
        page (int | Unset):  Default: 1.
        region (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MovieListPage
    """

    return sync_detailed(
        client=client,
        query=query,
        include_adult=include_adult,
        language=language,
        primary_release_year=primary_release_year,
        page=page,
        region=region,
        year=year,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str,
    include_adult: bool | Unset = False,
    language: str | Unset = "en-US",
    primary_release_year: int | Unset = UNSET,
    page: int | Unset = 1,
    region: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Response[Error | MovieListPage]:
    """Movie

     Search for movies by their original, translated and alternative titles.

    Args:
        query (str):
        include_adult (bool | Unset):  Default: False.
        language (str | Unset):  Default: 'en-US'.
        primary_release_year (int | Unset):
        page (int | Unset):  Default: 1.
        region (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MovieListPage]
    """

    kwargs = _get_kwargs(
        query=query,
        include_adult=include_adult,
        language=language,
        primary_release_year=primary_release_year,
        page=page,
        region=region,
        year=year,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    query: str,
    include_adult: bool | Unset = False,
    language: str | Unset = "en-US",
    primary_release_year: int | Unset = UNSET,
    page: int | Unset = 1,
    region: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Error | MovieListPage | None:
    """Movie

     Search for movies by their original, translated and alternative titles.

    Args:
        query (str):
        include_adult (bool | Unset):  Default: False.
        language (str | Unset):  Default: 'en-US'.
        primary_release_year (int | Unset):
        page (int | Unset):  Default: 1.
        region (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MovieListPage
    """

    return (
        await asyncio_detailed(
            client=client,
            query=query,
            include_adult=include_adult,
            language=language,
            primary_release_year=primary_release_year,
            page=page,
            region=region,
            year=year,
        )
    ).parsed
