"""create posts table

Revision ID: 918ca0d6f25f
Revises: 
Create Date: 2026-12-17 05:20:07.673101

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '918ca0d6f25f'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table('posts',sa.Column('id',sa.Integer(),nullable=False,primary_key=True),
                    sa.Column('tile',sa.String(),nullable=False))
    pass


def downgrade():
    op.drop_table('posts')
    pass
