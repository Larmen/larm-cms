from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional, Dict, Any


@dataclass
class Post:
    id: int
    title: str
    body: str
    excerpt: Optional[str] = None
    featured_image: Optional[str] = None
    tags: Optional[list] = None
    slug: Optional[str] = None
    status: str = "draft"  # draft | published
    published_at: Optional[str] = None
    created_at: str = datetime.utcnow().isoformat()
    updated_at: str = datetime.utcnow().isoformat()
    author_id: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
