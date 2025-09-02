"""Testing alembic

Revision ID: 85f721b946c1
Revises: 
Create Date: 2025-09-01 10:29:05.679755

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '85f721b946c1'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'calculations',
        sa.Column(
            'status', sa.String(50), nullable=True
        )
    )
    


def downgrade() -> None:
    op.drop_column('calculations', 'status')
