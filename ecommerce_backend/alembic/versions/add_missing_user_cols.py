"""add missing user columns

Revision ID: add_missing_user_cols
Revises: 6a2607415a70
Create Date: 2026-04-06 15:10:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'add_missing_user_cols'
down_revision = '6a2607415a70'
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Add missing columns to usuarios table
    op.add_column('usuarios', sa.Column('ciudad', sa.String(), nullable=True))
    op.add_column('usuarios', sa.Column('provincia', sa.String(), nullable=True))
    op.add_column('usuarios', sa.Column('codigo_postal', sa.String(), nullable=True))


def downgrade() -> None:
    # Remove the added columns
    op.drop_column('usuarios', 'codigo_postal')
    op.drop_column('usuarios', 'provincia')
    op.drop_column('usuarios', 'ciudad')