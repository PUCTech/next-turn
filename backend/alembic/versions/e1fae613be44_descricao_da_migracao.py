"""descricao_da_migracao

Revision ID: e1fae613be44
Revises: 46e379565183

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers
revision: str = 'e1fae613be44'
down_revision: Union[str, Sequence[str], None] = '46e379565183'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
