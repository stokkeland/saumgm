# SauMGM - Sauen Management System: billing, sales tax and bookkeeping for small businesses
# Copyright (C) 2026 J. Thomas Stokkeland - https://www.saumgm.com/
#
# This program is free software: you can redistribute it and/or modify it under the terms of the
# GNU General Public License as published by the Free Software Foundation, either version 3 of
# the License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
# without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU General Public License for more details. You should have received a copy of the
# GNU General Public License along with this program (the LICENSE file); if not, see
# <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""Digest weekdays: the days the reminders digest is sent on (organization.remind_weekdays)

Revision ID: a7c4d2e9b513
Revises: 6de73665add4
Create Date: 2026-12-25 10:00:00.000000
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "a7c4d2e9b513"
down_revision: str | None = "6de73665add4"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # Every day, as before; Admin -> Reminders narrows it (for example to Mondays only).
    op.add_column(
        "organization",
        sa.Column("remind_weekdays", sa.String(length=7), server_default="0123456", nullable=False),
    )


def downgrade() -> None:
    op.drop_column("organization", "remind_weekdays")
