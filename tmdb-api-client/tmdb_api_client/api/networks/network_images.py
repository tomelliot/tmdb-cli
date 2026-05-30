from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.network_images_response_200 import NetworkImagesResponse200
from ...types import Response


def _get_kwargs(
    network_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/network/{network_id}/images".format(
            network_id=quote(str(network_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | NetworkImagesResponse200 | None:
    if response.status_code == 200:
        response_200 = NetworkImagesResponse200.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | NetworkImagesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | NetworkImagesResponse200]:
    """Images

     Get the TV network logos by id.

    > ## **Note**
    > There are two image formats that are supported for companies, PNG's and SVG's.
    > You can see which type the original file is by looking at the `file_type` field.
    > We prefer SVG's as they are resolution independent and as such,
    > the width and height are only there to reflect the original asset that was uploaded.
    > An SVG can be scaled properly beyond those dimensions if you call them as a PNG.
    >
    > For more information about how SVG's and PNG's can be used, take a read through
    > [this document](https://developer.themoviedb.org/docs/images).

    Args:
        network_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NetworkImagesResponse200]
    """

    kwargs = _get_kwargs(
        network_id=network_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Error | NetworkImagesResponse200 | None:
    """Images

     Get the TV network logos by id.

    > ## **Note**
    > There are two image formats that are supported for companies, PNG's and SVG's.
    > You can see which type the original file is by looking at the `file_type` field.
    > We prefer SVG's as they are resolution independent and as such,
    > the width and height are only there to reflect the original asset that was uploaded.
    > An SVG can be scaled properly beyond those dimensions if you call them as a PNG.
    >
    > For more information about how SVG's and PNG's can be used, take a read through
    > [this document](https://developer.themoviedb.org/docs/images).

    Args:
        network_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NetworkImagesResponse200
    """

    return sync_detailed(
        network_id=network_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    network_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | NetworkImagesResponse200]:
    """Images

     Get the TV network logos by id.

    > ## **Note**
    > There are two image formats that are supported for companies, PNG's and SVG's.
    > You can see which type the original file is by looking at the `file_type` field.
    > We prefer SVG's as they are resolution independent and as such,
    > the width and height are only there to reflect the original asset that was uploaded.
    > An SVG can be scaled properly beyond those dimensions if you call them as a PNG.
    >
    > For more information about how SVG's and PNG's can be used, take a read through
    > [this document](https://developer.themoviedb.org/docs/images).

    Args:
        network_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NetworkImagesResponse200]
    """

    kwargs = _get_kwargs(
        network_id=network_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Error | NetworkImagesResponse200 | None:
    """Images

     Get the TV network logos by id.

    > ## **Note**
    > There are two image formats that are supported for companies, PNG's and SVG's.
    > You can see which type the original file is by looking at the `file_type` field.
    > We prefer SVG's as they are resolution independent and as such,
    > the width and height are only there to reflect the original asset that was uploaded.
    > An SVG can be scaled properly beyond those dimensions if you call them as a PNG.
    >
    > For more information about how SVG's and PNG's can be used, take a read through
    > [this document](https://developer.themoviedb.org/docs/images).

    Args:
        network_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NetworkImagesResponse200
    """

    return (
        await asyncio_detailed(
            network_id=network_id,
            client=client,
        )
    ).parsed
