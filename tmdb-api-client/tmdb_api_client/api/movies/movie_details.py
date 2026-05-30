from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.movie import Movie
from ...models.movie_details_append_to_response_item import MovieDetailsAppendToResponseItem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    movie_id: int,
    *,
    language: str | Unset = "en-US",
    append_to_response: list[MovieDetailsAppendToResponseItem] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["language"] = language

    json_append_to_response: list[str] | Unset = UNSET
    if not isinstance(append_to_response, Unset):
        json_append_to_response = []
        for append_to_response_item_data in append_to_response:
            append_to_response_item = append_to_response_item_data.value
            json_append_to_response.append(append_to_response_item)

    params["append_to_response"] = json_append_to_response

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/movie/{movie_id}".format(
            movie_id=quote(str(movie_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | Movie | None:
    if response.status_code == 200:
        response_200 = Movie.from_dict(response.json())

        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | Movie]:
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
    append_to_response: list[MovieDetailsAppendToResponseItem] | Unset = UNSET,
) -> Response[Error | Movie]:
    """Details

     Get the top level details of a movie by ID.

    Args:
        movie_id (int):
        language (str | Unset):  Default: 'en-US'.
        append_to_response (list[MovieDetailsAppendToResponseItem] | Unset): *
            `alternative_titles` - Append alternative titles for a movie * `similar` - Append similar
            movies based on genres and keywords

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Movie]
    """

    kwargs = _get_kwargs(
        movie_id=movie_id,
        language=language,
        append_to_response=append_to_response,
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
    append_to_response: list[MovieDetailsAppendToResponseItem] | Unset = UNSET,
) -> Error | Movie | None:
    """Details

     Get the top level details of a movie by ID.

    Args:
        movie_id (int):
        language (str | Unset):  Default: 'en-US'.
        append_to_response (list[MovieDetailsAppendToResponseItem] | Unset): *
            `alternative_titles` - Append alternative titles for a movie * `similar` - Append similar
            movies based on genres and keywords

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Movie
    """

    return sync_detailed(
        movie_id=movie_id,
        client=client,
        language=language,
        append_to_response=append_to_response,
    ).parsed


async def asyncio_detailed(
    movie_id: int,
    *,
    client: AuthenticatedClient | Client,
    language: str | Unset = "en-US",
    append_to_response: list[MovieDetailsAppendToResponseItem] | Unset = UNSET,
) -> Response[Error | Movie]:
    """Details

     Get the top level details of a movie by ID.

    Args:
        movie_id (int):
        language (str | Unset):  Default: 'en-US'.
        append_to_response (list[MovieDetailsAppendToResponseItem] | Unset): *
            `alternative_titles` - Append alternative titles for a movie * `similar` - Append similar
            movies based on genres and keywords

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Movie]
    """

    kwargs = _get_kwargs(
        movie_id=movie_id,
        language=language,
        append_to_response=append_to_response,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    movie_id: int,
    *,
    client: AuthenticatedClient | Client,
    language: str | Unset = "en-US",
    append_to_response: list[MovieDetailsAppendToResponseItem] | Unset = UNSET,
) -> Error | Movie | None:
    """Details

     Get the top level details of a movie by ID.

    Args:
        movie_id (int):
        language (str | Unset):  Default: 'en-US'.
        append_to_response (list[MovieDetailsAppendToResponseItem] | Unset): *
            `alternative_titles` - Append alternative titles for a movie * `similar` - Append similar
            movies based on genres and keywords

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Movie
    """

    return (
        await asyncio_detailed(
            movie_id=movie_id,
            client=client,
            language=language,
            append_to_response=append_to_response,
        )
    ).parsed
