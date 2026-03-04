import sys
import os
from logging.config import fileConfig

# Nhập thêm create_engine
from sqlalchemy import pool, create_engine
from alembic import context

# 1. Khai báo đường dẫn
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.core.config import settings
from app.db.session import Base
from app.models.user import User  
from app.models.todo import Todo  

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata

def run_migrations_offline() -> None:
    # ÉP DÙNG SETTINGS.DATABASE_URL
    context.configure(
        url=settings.DATABASE_URL,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    # ÉP TẠO ENGINE TRỰC TIẾP TỪ SETTINGS (Không thèm đọc file .ini nữa)
    connectable = create_engine(settings.DATABASE_URL, poolclass=pool.NullPool)

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()