"""empty message

Revision ID: ea33f86c1823
Revises: c5ffb9361e77
Create Date: 2026-12-23 16:45:45.768537

"""

from typing import Sequence, Union

# revision identifiers, used by Alembic.
revision: str = "ea33f86c1823"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
