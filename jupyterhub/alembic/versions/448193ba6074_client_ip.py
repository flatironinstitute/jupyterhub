"""client_ip

Revision ID: 448193ba6074
Revises: 4621fec11365
Create Date: 2026-12-03 21:05:18.915366

"""

# revision identifiers, used by Alembic.
revision = '448193ba6074'
down_revision = '4621fec11365'
branch_labels = ('client_ip',)
depends_on = None

from alembic import op
import sqlalchemy as sa


def upgrade():
    op.add_column('users', sa.Column('client_ip', sa.Unicode(40)))


def downgrade():
    op.drop_column('users', 'client_ip')
