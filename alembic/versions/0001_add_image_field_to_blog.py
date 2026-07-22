"""add image field to blog

Revision ID: 0001_add_image_field_to_blog
Revises: 
Create Date: 2026-07-22 00:00:00.000000
"""

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "0001_add_image_field_to_blog"
down_revision = None
branch_labels = None
default_schema = None


def upgrade() -> None:
    op.add_column(
        "blogs",
        sa.Column("image", sa.String(length=255), nullable=True),
    )


def downgrade() -> None:
    op.drop_column("blogs", "image")
