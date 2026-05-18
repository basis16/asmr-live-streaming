"""Sample ASMR live stream catalog.

This data powers both the homepage grid and the player page. The
records intentionally use stable Unsplash thumbnails and well-known
YouTube video IDs that are popular long-running relaxation/ASMR
streams. Replace ``youtube_id`` with your own broadcast ID when you
hook this up to a real streaming source.
"""

from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any


@dataclass(frozen=True)
class Stream:
    id: str
    title: str
    channel: str
    category: str
    description: str
    thumbnail: str
    youtube_id: str
    is_live: bool = True
    viewers: int = 0
    tags: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


STREAMS: list[Stream] = [
    Stream(
        id="forest-rain-ambience",
        title="Forest Rain Ambience",
        channel="Wild Quiet",
        category="Nature ASMR",
        description=(
            "Tetesan hujan lembut menyusup di antara dedaunan hutan rimbun. "
            "Cocok untuk meditasi, belajar, atau menemani tidur malam."
        ),
        thumbnail=(
            "https://images.unsplash.com/photo-1448375240586-882707db888b"
            "?auto=format&fit=crop&w=1200&q=80"
        ),
        youtube_id="JIH6mAcr8VY",
        viewers=1832,
        tags=["rain", "nature", "forest"],
    ),
    Stream(
        id="cozy-fireplace-crackle",
        title="Cozy Fireplace Crackle",
        channel="Hearth & Hush",
        category="Crackling",
        description=(
            "Suara kayu yang meretak di perapian hangat. Rasakan suasana "
            "rumah pegunungan di malam musim dingin yang tenang."
        ),
        thumbnail=(
            "https://images.unsplash.com/photo-1486520299386-6d106b22014b"
            "?auto=format&fit=crop&w=1200&q=80"
        ),
        youtube_id="L_LUpnjgPso",
        viewers=4521,
        tags=["fireplace", "crackling", "winter"],
    ),
    Stream(
        id="soft-whisper-lounge",
        title="Soft Whisper Lounge",
        channel="Velvet Nights",
        category="Whisper ASMR",
        description=(
            "Bisikan lembut, tapping, dan suara halus untuk memicu tingles "
            "dan membantumu rileks total sebelum tidur."
        ),
        thumbnail=(
            "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85"
            "?auto=format&fit=crop&w=1200&q=80"
        ),
        youtube_id="ZSt9tm3RoUU",
        viewers=967,
        tags=["whisper", "voice", "tingles"],
    ),
    Stream(
        id="rain-on-window-247",
        title="Rain on Window — 24/7",
        channel="Calm Cove",
        category="Rain ASMR",
        description=(
            "Hujan rintik-rintik tanpa henti mengetuk kaca jendela. "
            "Dengarkan sambil ngopi atau membaca buku favoritmu."
        ),
        thumbnail=(
            "https://images.unsplash.com/photo-1493314894560-5c412a56c17c"
            "?auto=format&fit=crop&w=1200&q=80"
        ),
        youtube_id="mPZkdNFkNps",
        viewers=2210,
        tags=["rain", "window", "thunder"],
    ),
]


def list_streams() -> list[Stream]:
    return list(STREAMS)


def get_stream(stream_id: str) -> Stream | None:
    for stream in STREAMS:
        if stream.id == stream_id:
            return stream
    return None
