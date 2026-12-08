"""create matkul table

Revision ID: d8e507cc95fe
Revises: 
Create Date: 2026-12-08 23:07:06.576046

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd8e507cc95fe'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table(
        'matkul',
        sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
        sa.Column('kode', sa.String(length=12), nullable=False),
        sa.Column('nama', sa.Text(), nullable=False),
        sa.Column('sks', sa.Integer(), nullable=False),
        sa.CheckConstraint(
            'sks BETWEEN 1 AND 6',
            name='matkul_sks_check'
        ),
        sa.PrimaryKeyConstraint('id', name='matkul_pkey'),
        sa.UniqueConstraint('kode', name='matkul_kode_key')
    )


def downgrade():
    op.drop_table('matkul')