from inscriptis import get_text


async def fetch(session, url) -> str:
    try:
        async with session.get(url) as response:
            html = await response.text()
            return get_text(html)
    except:
        return ''
