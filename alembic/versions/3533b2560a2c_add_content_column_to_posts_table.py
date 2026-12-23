"""add content column to posts table

Revision ID: 3533b2560a2c
Revises: 918ca0d6f25f
Create Date: 2026-12-20 01:44:43.733709

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3533b2560a2c'
down_revision: Union[str, Sequence[str], None] = '918ca0d6f25f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('posts',sa.Column('contant',sa.String(),nullable=False))
    pass


def downgrade():
    op.drop_column('posts','content')
    pass
