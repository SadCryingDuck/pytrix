from litestar import Litestar, get

SUPPORTED_VERSIONS = ["v1.19"]


@get("/_matrix/client/versions")
async def versions() -> dict[str, list[str]]:
    """
    https://spec.matrix.org/v1.19/client-server-api/#api-versions
    """
    return {"versions": SUPPORTED_VERSIONS}


def create_app() -> Litestar:
    return Litestar(route_handlers=[versions])
