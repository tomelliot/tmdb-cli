from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.movie_list_page import MovieListPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    movie_id: int,
    *,
    language: str | Unset = "en-US",
    page: int | Unset = 1,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["language"] = language

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/movie/{movie_id}/similar".format(
            movie_id=quote(str(movie_id), safe=""),
        ),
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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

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
    movie_id: int,
    *,
    client: AuthenticatedClient | Client,
    language: str | Unset = "en-US",
    page: int | Unset = 1,
) -> Response[Error | MovieListPage]:
    """Similar

     Get the similar movies based on genres and keywords.

    > **Note**
    > This method only looks for other items based on genres and plot keywords. As such, the results
    found here
    > are not always going to be perfect. Use it with that in mind.

    Args:
        movie_id (int):
        language (str | Unset):  Default: 'en-US'.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MovieListPage]
    """

    kwargs = _get_kwargs(
        movie_id=movie_id,
        language=language,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    movie_id: int,
    *,
    client: AuthenticatedClient | Client,
    language: str | Unset = "en-US",
    page: int | Unset = 1,
) -> Error | MovieListPage | None:
    """Similar

     Get the similar movies based on genres and keywords.

    > **Note**
    > This method only looks for other items based on genres and plot keywords. As such, the results
    found here
    > are not always going to be perfect. Use it with that in mind.

    Args:
        movie_id (int):
        language (str | Unset):  Default: 'en-US'.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MovieListPage
    """

    return sync_detailed(
        movie_id=movie_id,
        client=client,
        language=language,
        page=page,
    ).parsed


async def asyncio_detailed(
    movie_id: int,
    *,
    client: AuthenticatedClient | Client,
    language: str | Unset = "en-US",
    page: int | Unset = 1,
) -> Response[Error | MovieListPage]:
    """Similar

     Get the similar movies based on genres and keywords.

    > **Note**
    > This method only looks for other items based on genres and plot keywords. As such, the results
    found here
    > are not always going to be perfect. Use it with that in mind.

    Args:
        movie_id (int):
        language (str | Unset):  Default: 'en-US'.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MovieListPage]
    """

    kwargs = _get_kwargs(
        movie_id=movie_id,
        language=language,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    movie_id: int,
    *,
    client: AuthenticatedClient | Client,
    language: str | Unset = "en-US",
    page: int | Unset = 1,
) -> Error | MovieListPage | None:
    """Similar

     Get the similar movies based on genres and keywords.

    > **Note**
    > This method only looks for other items based on genres and plot keywords. As such, the results
    found here
    > are not always going to be perfect. Use it with that in mind.

    Args:
        movie_id (int):
        language (str | Unset):  Default: 'en-US'.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MovieListPage
    """

    return (
        await asyncio_detailed(
            movie_id=movie_id,
            client=client,
            language=language,
            page=page,
        )
    ).parsed
