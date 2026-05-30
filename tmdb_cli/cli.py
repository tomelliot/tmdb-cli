"""Click CLI built by introspecting the generated tmdb_api_client package.

Walks tmdb_api_client.api.<tag>.<endpoint>, reads each endpoint's sync()
signature, and registers a Click command per endpoint. Re-running
openapi-python-client picks up new endpoints with no edits here.
"""

from __future__ import annotations

import datetime as dt
import enum
import importlib
import inspect
import json
import os
import pkgutil
import sys
import types as pytypes
import typing
from typing import Any, get_args, get_origin

import click
from dotenv import load_dotenv

from tmdb_api_client import AuthenticatedClient
from tmdb_api_client.types import Unset

BASE_URL = "https://api.themoviedb.org/3"


def _jsonable(x: Any) -> Any:
    if hasattr(x, "to_dict"):
        return x.to_dict()
    if isinstance(x, list):
        return [_jsonable(i) for i in x]
    if isinstance(x, dict):
        return {k: _jsonable(v) for k, v in x.items()}
    if isinstance(x, enum.Enum):
        return x.value
    return x


def _strip_unset_and_none(annotation: Any) -> Any:
    origin = get_origin(annotation)
    if origin is typing.Union or origin is pytypes.UnionType:
        kept = [a for a in get_args(annotation) if a is not Unset and a is not type(None)]
        if len(kept) == 1:
            return kept[0]
        return str
    return annotation


def _click_type_for(py_type: Any) -> tuple[Any, bool]:
    origin = get_origin(py_type)
    if origin is list:
        item = (get_args(py_type) or [str])[0]
        item_click, _ = _click_type_for(_strip_unset_and_none(item))
        return item_click, True
    if py_type is str:
        return str, False
    if py_type is int:
        return int, False
    if py_type is float:
        return float, False
    if py_type is bool:
        return bool, False
    if inspect.isclass(py_type) and issubclass(py_type, dt.date):
        return click.DateTime(["%Y-%m-%d"]), False
    if inspect.isclass(py_type) and issubclass(py_type, enum.Enum):
        return click.Choice([str(e.value) for e in py_type]), False
    return str, False


def _make_command(mod: pytypes.ModuleType) -> click.Command | None:
    fn = getattr(mod, "sync", None)
    if fn is None or not callable(fn):
        return None
    try:
        hints = typing.get_type_hints(fn)
    except Exception:
        hints = {}
    sig = inspect.signature(fn)

    decorators: list = [
        click.option(
            "--raw",
            "_raw",
            is_flag=True,
            default=False,
            help="Bypass the generated parser and emit raw response JSON.",
        )
    ]
    for pname, param in sig.parameters.items():
        if pname == "client":
            continue
        py_type = _strip_unset_and_none(hints.get(pname, str))
        click_type, multiple = _click_type_for(py_type)
        opt = f"--{pname.replace('_', '-')}"

        if param.kind == inspect.Parameter.POSITIONAL_OR_KEYWORD:
            decorators.append(click.argument(pname, type=click_type))
            continue

        has_default = param.default is not inspect.Parameter.empty
        default = param.default if has_default else None
        if isinstance(default, Unset):
            default = None

        if py_type is bool:
            kebab = pname.replace("_", "-")
            decorators.append(
                click.option(f"--{kebab}/--no-{kebab}", pname, default=default)
            )
        elif multiple:
            decorators.append(
                click.option(opt, pname, type=click_type, multiple=True, required=not has_default)
            )
        else:
            decorators.append(
                click.option(
                    opt,
                    pname,
                    type=click_type,
                    default=default,
                    required=not has_default,
                    show_default=default is not None,
                )
            )

    get_kwargs = getattr(mod, "_get_kwargs", None)

    @click.pass_context
    def callback(ctx: click.Context, **kwargs: Any) -> None:
        raw = kwargs.pop("_raw", False)
        call_kwargs: dict[str, Any] = {}
        for k, v in kwargs.items():
            if v is None or v == ():
                continue
            call_kwargs[k] = list(v) if isinstance(v, tuple) else v
        client = ctx.obj["client"]

        def _raw_fetch() -> str:
            req = get_kwargs(**call_kwargs)
            response = client.get_httpx_client().request(**req)
            return response.text

        if raw and get_kwargs is not None:
            click.echo(_raw_fetch())
            return

        try:
            result = fn(client=client, **call_kwargs)
        except (TypeError, ValueError, AttributeError, KeyError) as parse_err:
            if get_kwargs is None:
                click.echo(f"Error: {parse_err}", err=True)
                sys.exit(1)
            click.echo(
                f"# generated parser failed ({parse_err}); falling back to raw JSON",
                err=True,
            )
            click.echo(_raw_fetch())
            return
        except Exception as exc:
            click.echo(f"Error: {exc}", err=True)
            sys.exit(1)

        if result is None:
            click.echo("(empty response)")
            return
        click.echo(json.dumps(_jsonable(result), indent=2, default=str))

    name = mod.__name__.rsplit(".", 1)[-1].replace("_", "-")
    doc = ((fn.__doc__ or "").strip().splitlines() or [""])[0]
    wrapped: Any = callback
    for deco in reversed(decorators):
        wrapped = deco(wrapped)
    return click.command(name=name, help=doc)(wrapped)


def _build_commands(root: click.Group) -> None:
    api_pkg = importlib.import_module("tmdb_api_client.api")
    for info in pkgutil.iter_modules(api_pkg.__path__):
        if not info.ispkg:
            continue
        try:
            tag_mod = importlib.import_module(f"{api_pkg.__name__}.{info.name}")
        except Exception:
            continue
        group = click.Group(name=info.name.replace("_", "-"))
        for endp in pkgutil.iter_modules(tag_mod.__path__):
            if endp.ispkg:
                continue
            try:
                endp_mod = importlib.import_module(f"{tag_mod.__name__}.{endp.name}")
            except Exception:
                continue
            cmd = _make_command(endp_mod)
            if cmd is not None:
                group.add_command(cmd)
        if group.commands:
            root.add_command(group)


@click.group()
@click.option(
    "--token",
    default=None,
    help="TMDB bearer token. Defaults to TMDB_API_TOKEN from env or .env.",
)
@click.pass_context
def main(ctx: click.Context, token: str | None) -> None:
    """TMDB API CLI — generated from openapi.yml."""
    load_dotenv()
    token = token or os.environ.get("TMDB_API_TOKEN")
    if not token:
        click.echo(
            "Missing TMDB API token. Set TMDB_API_TOKEN in your environment "
            "or .env, or pass --token.",
            err=True,
        )
        sys.exit(1)
    ctx.ensure_object(dict)
    ctx.obj["client"] = AuthenticatedClient(base_url=BASE_URL, token=token)


_build_commands(main)


if __name__ == "__main__":
    main()
