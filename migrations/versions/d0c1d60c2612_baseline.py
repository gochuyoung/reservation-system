"""baseline

Revision ID: d0c1d60c2612
Revises:
Create Date: 2026-12-16 12:27:40.658741

"""

from collections.abc import Sequence

# revision identifiers, used by Alembic.
revision: str = "d0c1d60c2612"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""


def downgrade() -> None:
    """Downgrade schema."""
